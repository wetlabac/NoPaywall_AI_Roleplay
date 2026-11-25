# NoPaywall_AI_Roleplay

**NoPaywall_AI_Roleplay** is a fully local, self-hosted AI roleplay and image generation stack for Windows. It is designed for users who want complete control over their AI experience without mandatory paid cloud subscriptions.

The project combines local text generation, an interactive roleplay interface, and AI image generation. Most of the processing takes place on your own hardware, helping you maintain privacy and avoid recurring subscription costs.

The stack includes **Ollama**, **SillyTavern**, **ComfyUI**, custom extensions, and Telegram bot integration for convenient control.

One of the key features is automatic character LoRA integration: the system can identify the active character, find its corresponding LoRA, and retrieve its trigger word from embedded metadata or Civitai.

---

## ❤️ Support the Developer

If you find this project useful, please consider supporting its development.

This project is created to give people access to powerful local AI tools without forcing them into expensive subscriptions or cloud services.

Maintaining and improving a project like this takes time and effort. Your support helps with:

- Developing new features and improvements.
- Fixing bugs and maintaining compatibility.
- Improving installation instructions and documentation.
- Making local AI more accessible to everyone.

**You can support the project here:**

- **Boosty:** https://boosty.to/wetlabac
- **Tribute:** https://web.tribute.tg/e/1Pz

Every contribution is appreciated. Thank you for supporting independent development!

---

## 📸 Screenshots

### Telegram Bot & SillyTavern Extension

| Telegram Bot Control | SillyTavern Extension Menu |
| :---: | :---: |
| ![Telegram Bot](screenshots/bot.png) | ![Extension Menu](screenshots/Buttons_and_fuctions.png) |

### Extension Settings & Prompt Editing

| Extension Settings | Prompt Editing Window |
| :---: | :---: |
| ![Extension Settings](screenshots/Extension.png) | ![Prompt Editing](screenshots/Promt_edit_window.png) |

---

## ✨ Main Features

### 🧠 Local AI Text Generation

- Run language models locally using Ollama.
- Connect Ollama to SillyTavern.
- Create and manage AI characters.
- Enjoy roleplay without relying on paid text-generation APIs.

### 🎨 Local AI Image Generation

- Generate images using ComfyUI.
- Connect image generation directly to SillyTavern.
- Analyze images and automatically generate descriptive tags.
- Edit prompts and customize image generation settings.

### 🧩 Automatic Character LoRA Integration

The custom SillyTavern extension can automatically connect the active character to its corresponding LoRA model.

The process works as follows:

1. The extension identifies the currently selected character in SillyTavern.
2. It searches for a matching LoRA file in ComfyUI.
3. It attempts to retrieve the LoRA trigger word from the file's embedded metadata.
4. If the required metadata is unavailable, the extension can request the LoRA information from Civitai using the file's SHA256 hash.
5. The retrieved trigger word is automatically added to the positive prompt.
6. The corresponding LoRA is applied during image generation.

**Two metadata sources are supported:**

- **Embedded metadata:** information stored directly inside the LoRA file.
- **Civitai:** model version information and trained words retrieved by matching the file's SHA256 hash.

This means that LoRAs without readable embedded metadata can still be recognized if their exact file hash is available on Civitai.

**Important:** Civitai lookup requires an internet connection. If neither embedded metadata nor a matching Civitai entry provides a usable trigger word, generation is cancelled rather than using an unreliable or incorrect character trigger.

### 🤖 Telegram Bot Integration

- Control selected functions of your local AI stack through Telegram.
- Start and stop supported services using the provided scripts.
- Convenient remote interaction with your local setup.

---

## 📦 Components & Credits

This project stands on the shoulders of giants. Huge thanks to the original authors and developers whose work makes it possible.

### Core Applications

- **SillyTavern:** The frontend for interacting with LLMs. [GitHub](https://github.com/SillyTavern/SillyTavern) | [Documentation](https://docs.sillytavern.app/). Licensed under **AGPL-3.0**.
- **ComfyUI:** The node-based interface for Stable Diffusion and other image generation workflows. [GitHub](https://github.com/comfyanonymous/ComfyUI) | [Portable Download](https://github.com/comfyanonymous/ComfyUI/releases/latest/download/ComfyUI_windows_portable_nvidia.7z). Licensed under **GPL-3.0**.
- **Ollama:** Local LLM runner. [Website](https://ollama.com/). Licensed under **MIT**.

### Models Used

- **Text Generation:** [Ministral-3-8B-Nymphaea-RP](https://huggingface.co/0xA50C1A1/Ministral-3-8B-Nymphaea-RP) by `0xA50C1A1`. Licensed under **Apache-2.0**.
- **Image Generation (Checkpoint):** [WAI-NSFW-Illustrious-17](https://tensor.art/models/990778216270553015) by WAI0731. License: **CreativeML OpenRAIL-M** (via base model). The author permits commercial use of generated images but prohibits reselling the model itself.
- **Tagging Models:** `wd-eva02-large-tagger-v3` (automatically downloaded) and [v2ray/deepgelbooru](https://huggingface.co/v2ray/deepgelbooru) by v2ray. DeepGelbooru is licensed under **MIT**.

### Custom Nodes & Extensions

- **SillyTavern Image Extension:** Based on [Image-gen-kazuma](https://github.com/Arif-salah/Image-gen-kazuma) by Arif-salah. Licensed under **MIT**. Heavily modified in this repository to support the dual-tagger workflow, API integration, and automatic character LoRA handling.
- **ComfyUI Node (WD Tagger):** [ComfyUI-WD-Timm-Tagger](https://github.com/bedovyy/ComfyUI-WD-Timm-Tagger) by bedovyy. Licensed under **MIT**.
- **ComfyUI Node (ImgUtils):** [comfyui-imgutils](https://github.com/xiaden/comfyui-imgutils) by xiaden. Licensed under **MIT**.
- **ComfyUI Node (LoRA Metadata API):** `ult_generation_lora_metadata`, developed for this project. Provides a local API endpoint that retrieves LoRA metadata and trigger words from embedded metadata or Civitai.

---

# 🚀 Installation Guide

This guide is intended for Windows users, including those who have little or no previous experience with local AI software.

## Requirements

- Windows 10 or Windows 11.
- NVIDIA GPU recommended.
- 8 GB VRAM or more recommended for the included image generation setup.
- RTX 3070 Ti (8 GB VRAM) is one of the hardware configurations targeted by this project.
- Node.js LTS for SillyTavern.
- Git (recommended).
- Sufficient disk space for AI models and dependencies.

**Note:** Performance depends on the selected models, image resolution, generation settings, and available system memory. An 8 GB GPU may require optimized settings.

## Step 1. Install SillyTavern

1. Install [Node.js LTS](https://nodejs.org/).
2. Install [Git](https://git-scm.com/downloads).
3. Open a terminal in the folder where you want to install SillyTavern.
4. Run:

```bash
git clone https://github.com/SillyTavern/SillyTavern -b release
```

5. Open the newly created `SillyTavern` folder.
6. Follow the official Windows startup instructions in the [SillyTavern documentation](https://docs.sillytavern.app/).

## Step 2. Install Ollama

1. Download Ollama from the [official website](https://ollama.com/).
2. Install it.
3. Download a compatible language model.
4. Start Ollama and make sure it is running.
5. Configure SillyTavern to connect to your local Ollama server.

Official documentation: https://github.com/ollama/ollama

The model used in this project is listed in the Models Used section above.

## Step 3. Install ComfyUI

1. Download the NVIDIA portable version of ComfyUI:

   https://github.com/comfyanonymous/ComfyUI/releases/latest/download/ComfyUI_windows_portable_nvidia.7z

2. Extract the archive to a folder of your choice.

   Example:

```text
E:\AI\ComfyUI\
```

3. Start ComfyUI using its NVIDIA startup script.
4. Wait until the interface is available.
5. Open the ComfyUI interface in your browser.

For the portable version, the main ComfyUI directory is usually:

```text
ComfyUI_windows_portable\ComfyUI\
```

## Step 4. Install the Required ComfyUI Custom Nodes

Some project features depend on additional ComfyUI custom nodes.

The required nodes include:

- ComfyUI-WD-Timm-Tagger
- comfyui-imgutils
- ult_generation_lora_metadata

### Installing the LoRA Metadata Node

The `ult_generation_lora_metadata` node is included in this repository.

**You do not need to add it manually to an image generation workflow.** It works in the background and provides an API endpoint for the SillyTavern extension.

Follow these steps:

1. Open the downloaded or cloned `NoPaywall_AI_Roleplay` repository.
2. Locate:

```text
ComfyUI_Custom_Nodes\ult_generation_lora_metadata\
```

3. Copy the entire `ult_generation_lora_metadata` folder.
4. Open your ComfyUI installation directory.
5. Navigate to:

```text
ComfyUI_windows_portable\ComfyUI\custom_nodes\
```

6. Paste the folder there.

Your final directory structure should look like this:

```text
ComfyUI_windows_portable\
└── ComfyUI\
    └── custom_nodes\
        └── ult_generation_lora_metadata\
            └── __init__.py
```

7. Completely restart ComfyUI.

### How to Check if the Node Is Installed Correctly

After restarting ComfyUI, check its console window.

You should see:

```text
Ult Generation LoRA metadata endpoint loaded.
```

This confirms that the custom node has registered its API endpoint.

The endpoint is:

```text
http://127.0.0.1:8188/ult_generation/lora_metadata
```

It is used internally by the SillyTavern extension.

**You do not need to create a workflow node, connect model inputs, or change your ComfyUI graph to use this functionality.**

### How the LoRA Metadata Node Works

When SillyTavern requests metadata for a character LoRA:

1. ComfyUI locates the requested LoRA file.
2. The custom node calculates its SHA256 hash.
3. It checks whether a trigger word can be obtained from embedded metadata.
4. If necessary, it queries the Civitai API using the SHA256 hash.
5. It returns the available trigger word and metadata to the SillyTavern extension.

The node caches successful lookups during the current ComfyUI session to reduce unnecessary requests.

**Internet access is required for Civitai fallback lookups.** Local generation itself does not require Civitai.

## Step 5. Install the Project Extension

1. Open your SillyTavern installation directory.
2. Locate the extension installation directory according to the SillyTavern extension instructions.
3. Install the `Ult_generation` extension from this repository.
4. Make sure the extension's `index.js` and other required files are placed in the correct extension folder.
5. Restart or refresh SillyTavern.
6. Open the extension settings and configure the ComfyUI connection.

Make sure the extension and ComfyUI are running on the same addresses configured in your installation.

## Step 6. Install and Configure LoRA Models

1. Download the LoRA models you want to use.
2. Place them in the ComfyUI LoRA directory:

```text
ComfyUI\models\loras\
```

3. Make sure the LoRA filename corresponds to the character name used in SillyTavern.

For example:

```text
Character: Miyabi Hoshimi

LoRA:
Miyabi_Hoshimi.safetensors
```

4. Open the corresponding character chat in SillyTavern.
5. Start image generation through the project extension.

The extension will search for the matching LoRA and attempt to retrieve its trigger word automatically.

You do not need to manually enter the trigger word when it can be identified from the available metadata.

## Step 7. Start the AI Stack

Use the provided startup scripts in the repository to launch the supported services.

The project includes scripts for managing the AI stack and Telegram bot.

Make sure the following services are running before generating images:

- Ollama (for local text generation).
- SillyTavern (for character interaction and extension control).
- ComfyUI (for image generation).

---

# 🔧 Troubleshooting

### The LoRA Is Not Found

Check that:

- The LoRA file is located in `ComfyUI\models\loras`.
- The filename corresponds to the character name.
- ComfyUI has been restarted after adding new LoRA files.

### No Trigger Word Was Found

The extension can retrieve trigger words from embedded metadata or Civitai.

If neither source contains usable information:

- Check that the LoRA file is the correct one.
- Make sure ComfyUI has internet access.
- Check whether the exact LoRA file is available on Civitai.
- Remember that Civitai lookup relies on an exact SHA256 hash match.

A different version or modified LoRA file may have a different hash.

Generation is cancelled when a reliable trigger word cannot be obtained.

### The LoRA Metadata API Is Not Working

Check that:

1. The `ult_generation_lora_metadata` folder is inside ComfyUI's `custom_nodes` directory.
2. The folder contains `__init__.py`.
3. ComfyUI has been completely restarted.
4. The ComfyUI console does not show an import or dependency error.
5. ComfyUI is accessible at the address configured in SillyTavern.

### Civitai Lookup Fails

Possible reasons:

- No internet connection.
- Civitai is temporarily unavailable.
- The LoRA hash does not match any known Civitai model version.
- The model version does not contain usable trained words.

The system does not invent trigger words when metadata cannot be retrieved.

---

## 🔗 Useful Links

- [NoPaywall_AI_Roleplay GitHub Repository](https://github.com/wetlabac/NoPaywall_AI_Roleplay)
- [SillyTavern Documentation](https://docs.sillytavern.app/)
- [ComfyUI GitHub](https://github.com/comfyanonymous/ComfyUI)
- [Ollama Website](https://ollama.com/)
- [Civitai](https://civitai.com/)

---

## ⚖️ License & Third-Party Credits

This repository integrates and modifies third-party software and models. Each component remains subject to its original license and terms of use.

Please respect the licenses and usage restrictions of the original authors.

The project-specific scripts, configuration, and custom integrations are maintained in this repository. Refer to the individual component repositories for their respective licenses.

---

**Thank you for using NoPaywall_AI_Roleplay!**

If you enjoy the project, consider supporting its development:

- [Boosty](https://boosty.to/wetlabac)
- [Tribute](https://web.tribute.tg/e/1Pz)

Your support makes continued development possible. ❤️
