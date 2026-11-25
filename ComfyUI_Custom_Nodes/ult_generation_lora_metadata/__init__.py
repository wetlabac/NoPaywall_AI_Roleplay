
import hashlib
import logging
import requests
import folder_paths

from aiohttp import web
from server import PromptServer
from safetensors import safe_open

logger = logging.getLogger("ult_generation_lora_metadata")

CACHE = {}


def calculate_sha256(path):
    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def find_trigger(metadata):
    if not metadata:
        return None

    trained_words = metadata.get("trainedWords")

    if isinstance(trained_words, list):
        words = trained_words
    elif isinstance(trained_words, str):
        words = trained_words.split(",")
    else:
        return None

    for word in words:
        word = str(word).strip()

        if word:
            return word

    return None


@PromptServer.instance.routes.get("/ult_generation/lora_metadata")
async def lora_metadata(request):
    name = request.query.get("name", "").strip()

    if not name:
        return web.json_response({
            "ok": False,
            "error": "LoRA name was not provided."
        }, status=400)

    available = folder_paths.get_filename_list("loras")

    if name not in available:
        return web.json_response({
            "ok": False,
            "error": f'LoRA "{name}" was not found in ComfyUI.'
        }, status=404)

    path = folder_paths.get_full_path("loras", name)

    if not path:
        return web.json_response({
            "ok": False,
            "error": "Could not resolve LoRA file path."
        }, status=404)

    try:
        sha256 = calculate_sha256(path)

        if sha256 in CACHE:
            return web.json_response(CACHE[sha256])

        embedded_trigger = None

        try:
            with safe_open(path, framework="pt", device="cpu") as f:
                metadata = f.metadata() or {}
                embedded_trigger = find_trigger(metadata)
        except Exception as e:
            logger.warning("Could not read embedded LoRA metadata: %s", e)

        if embedded_trigger:
            result = {
                "ok": True,
                "trigger": embedded_trigger,
                "source": "embedded_metadata",
                "sha256": sha256
            }

            CACHE[sha256] = result
            return web.json_response(result)

        url = (
            "https://civitai.com/api/v1/model-versions/by-hash/"
            + sha256
        )

        response = requests.get(url, timeout=30)

        if response.status_code == 404:
            return web.json_response({
                "ok": True,
                "trigger": None,
                "reason": "This LoRA hash was not found on Civitai."
            })

        response.raise_for_status()

        data = response.json()
        trigger = find_trigger(data)

        if not trigger:
            return web.json_response({
                "ok": True,
                "trigger": None,
                "reason": "Civitai did not provide a trigger word."
            })

        result = {
            "ok": True,
            "trigger": trigger,
            "source": "civitai_trainedWords",
            "sha256": sha256,
            "civitai_version_id": data.get("id")
        }

        CACHE[sha256] = result

        logger.info(
            "Found LoRA trigger: %s (Civitai version: %s)",
            trigger,
            data.get("id")
        )

        return web.json_response(result)

    except Exception as e:
        logger.exception("LoRA metadata lookup failed")

        return web.json_response({
            "ok": False,
            "error": str(e)
        }, status=500)


logger.info("Ult Generation LoRA metadata endpoint loaded.")
