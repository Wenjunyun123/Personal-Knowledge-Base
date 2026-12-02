---
author: lencx
source: AI整理 - X (Twitter)
url: https://x.com/lencx_/status/2126831339710403045?a=WDH4z3GbN0F2jsKknhE&s=19
saved: 2026-11-29 23:44:24
tags:
  - 笔记同步助手
id: 87f13f4c-4e23-42a0-bcaf-6a24b5d296b7
---

作者：lencx

## 项目概览

Kandinsky ImageSR 2.0 是 Kandinsky Lab 开源的超分辨率（图像超分 / 放大）模型。它可以在**原尺寸**下对画面进行通透度修复，也能直接把宽高**放大到 2 倍或 4 倍**（例如把 1024×1024 放大到 4096×4096）。

Kandinsky ImageSR 2.0 is an open-source super-resolution model from Kandinsky Lab. It can restore and clean up images at their original resolution, and it can also directly upscale the width and height by 2× or 4× (for example, from 1024×1024 to 4096×4096).

### 适用场景

-   手头有需要**提清晰度**的图片，希望在原尺寸下修复得更通透。
-   需要把图片**直接放大**到 2 倍或 4 倍尺寸用于后续使用。

Useful when you have images that need sharpening at their native size, or when you simply want to upscale them to 2× or 4× dimensions.

![[笔记同步助手/images/cde819d60fe77116568259fd14c97f0f_MD5.jpg|Kandinsky ImageSR 2.0 在线体验界面，可上传图片并选择放大倍数与创造力参数]]

Kandinsky ImageSR 2.0 在线体验界面，可上传图片并选择放大倍数与创造力参数

## 使用门槛：不用写提示词

它没有使用门槛：**不需要写提示词**，也省去了庞大的文本编码器。用户只需调整 **0–8 档的「创造力」参数**，便能在「忠实原图」与「补全细节」之间找到平衡。

There is no prompt engineering involved, and no large text encoder is needed. The only knob is a creativity parameter with values from 0 to 8, letting you balance between staying faithful to the original and letting the model invent extra detail.

### 效果与局限

-   发丝、织物纹理、物体边缘的还原效果不错。
-   对于原本就**高度模糊**的小字或五官，AI 推断出的细节仍会有偏移。

Hair strands, fabric textures and object edges are restored well. However, for text or facial features that were already extremely blurry in the source, the details inferred by the model will still drift from the original.

![[笔记同步助手/images/7396f192ab55418b2990c16f701c25af_MD5.jpg|放大结果对比：原图、2 倍与 4 倍输出，以及创造力参数滑块示意]]

放大结果对比：原图、2 倍与 4 倍输出，以及创造力参数滑块示意

## 技术规格

-   **模型规模：**4B 参数，靠**分块推理**（tiling）把显存占用压到较低水平。
-   **显存与速度：**在 H100 上，1K 输入放大到 4K 的峰值显存约 **9.35 GB**；编译后跑完大概 **4 秒**。
-   **本地部署：**官方也提供了 **GGUF 量化版**，方便在本地运行。
-   **协议与下载：**核心权重为 **MIT 协议**，可在 Hugging Face 上直接下载。

The model has 4B parameters and uses tiled inference to keep VRAM usage low. On an H100, upscaling 1K to 4K peaks at about 9.35 GB of VRAM and takes roughly 4 seconds after compilation. Official GGUF quantized versions are also available for local inference. The core weights are released under the MIT license and can be downloaded directly from Hugging Face.

## 相关链接

-   模型下载：[https://t.co/gHBrVkxHVU](https://t.co/gHBrVkxHVU)
-   在线体验：[https://t.co/WjBkxUMCGs](https://t.co/WjBkxUMCGs)

## 全文整理

手头有需要提升清晰度或放大的图片，可以试试 Kandinsky Lab 开源的 Kandinsky ImageSR 2.0。它能在原尺寸下把画面修得更通透，也能直接将图片的宽、高放大至 2 倍或 4 倍，例如把 1024×1024 的图片放大到 4096×4096。

使用门槛不高，无需编写提示词，也省去了庞大的文本编码器。用户只需调整 0–8 档的创造力参数，就能在“忠实原图”和“补全细节”之间找到平衡。它对发丝、织物纹理和物体边缘的还原效果不错，但如果原图中的小字或五官已经高度模糊，AI 推断出的细节仍可能存在偏差。

该模型拥有 4B 参数，通过分块推理将显存占用压得较低。在 H100 上进行 1K 放大至 4K 时，峰值显存约为 9.35 GB；编译完成后，运行一次大约需要 4 秒。官方还提供了 GGUF 量化版，方便用户在本地运行。模型的核心权重采用 MIT 协议，可直接在 Hugging Face 上下载。

相关链接：

-   模型下载：[https://t.co/gHBrVkxHVU](https://t.co/gHBrVkxHVU)
-   在线体验：[https://t.co/WjBkxUMCGs](https://t.co/WjBkxUMCGs)

视频时长 46秒 · 计费 4 积分 · 积分余额 1084

AI整理设置可以[点此调整](https://my.bijitongbu.site/settings)

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/3b994a3c-532e-45fc-bcd2-3bdb473b9648?u=https%3A%2F%2Fx.com%2Flencx_%2Fstatus%2F2126831339710403045%3Fa%3DWDH4z3GbN0F2jsKknhE%26s%3D19&s=vtoa)