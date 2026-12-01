# WANGP-CN

-----
<p align="center">
<b>WANGP-CN（WanGP 中文版）：为「显存贫民」打造的最好的开源生成式模型集成应用</b>
</p>
<p align="center">
  <a href="README_EN.md">English</a> | 简体中文
</p>

> **关于本仓库**：WANGP-CN 是 [deepbeepmeep/WanGP](https://github.com/deepbeepmeep/WanGP)（基于上游 v20.30）的中文版分支，唯一新增功能是*把界面完整中文化*（含主界面、全部插件页签、选项标签与按钮文案），并修复了中文标签下插件页签初始化失败的问题。
>
> 想要中文界面请克隆本仓库：`git clone https://github.com/zkzkq/WANGP-CN.git`；跟随上游更新可 `git remote add upstream https://github.com/deepbeepmeep/WanGP.git` 后合并 `upstream/main`。

WanGP 是开源生成式模型的一站式超级应用：创作视频、图像、音乐、语音与 3D 资产，然后走进可交互的世界。在你自己的 GPU 上本地运行，使用浏览器界面，或让 **Deepy Prime** 把你的想法变成成品。

## 亮点

| 模态 | 支持的模型 |
| --- | --- |
| **视频** | **Wan 2.1/2.2** 及衍生模型、**MiniMax H3**、**LTX-2/2.3/2.5**、**Hunyuan Video 1/1.5**、**LongCat**、**Kandinsky**、**LTXV**、**MagiHuman** |
| **图像** | **Fibo 2.0**、**Flux 3 Klein** 与 **Flux 1/2**、**MOSS Image / Edit**、**Krea 2**、**Qwen Image**、**Z-Image**、**SenseNova**、**Ideogram 4**、**HiDream** |
| **音频 / TTS** | **Fish Audio Drama 3**、**MOSS-TTS v1.5**、**Qwen3 TTS**、**MiniMax H3 声音克隆**、**Ace Step 1/2/XL**、**Omnivoice**、**Index TTS2/2.5**、**KugelAudio**、**HeartMula**、**Chatterbox**、**Minimax Music**、**Stable Audio 3** |
| **3D** | **Hunyuan3D 2.1**、**TRELLIS.2**、**TripoSG**、**TripoSplat**（含 **Idol**）、**PartCrafter**、**WorldMirror 2.0**、**MapAnything**、**Depth Anything 3 Points**、**MoGe-2** |
| **交互世界** | 文生世界 **Hy-Nomas 8B**；图生世界 **EVOKE Turbo 14B**。行走、环顾、触发事件、保存旅程。 |

### 创造一个世界，然后去探索它

- **键盘探索**：在**世界（Worlds）画廊**中打开生成的世界，按下**探索（Explore）**，用 WASD 行走、方向键转动视角。每一步移动都会生成场景的下一部分。
- **留住你的发现**：截取画面、把旅程录成视频，或**保存世界（Save World）**以便日后继续。保存的 `.wgpworld` 可以通过移动指令续接，也可以让 Deepy 来扩展它。
- **自由权衡**：可调节内存占用；Hy-Nomas 还可调节画质与移动长度。**8 GB 显存即可上手**；探索速度取决于模型、设置与 GPU。

### Deepy Prime——从一个想法到一件成品

- **本地创作助手**：规划并执行图像、视频、语音、音乐、3D 与世界生成，检查结果并在对话中迭代打磨。
- **同样显存，更多上下文**：**Q4 KV 缓存**可在相同显存预算内容纳约 4 倍的对话上下文。
- **调研与寻找素材**：可选的联网搜索可以查资料、找视觉参考；Deepy 还能在 Hugging Face 与 Civitai 上寻找兼容的 LoRA。联网默认关闭；Civitai 下载需要你的 API Key。
- **用 Python 与 Media Flow 创作**：制作精确的文字排版、图表、字幕与程序化 3D 道具；批量自动化处理，以及对长视频进行修复、超分与平滑且保留原音轨。
- **Deepy 应用——开发预览**：让 Deepy 用生成的素材搭建游戏、互动故事、音乐玩具与可探索的 3D 场景。在 WanGP 中游玩、保留进度、分享 `.wgpapp` 文件，并可在后续对话中持续改进。

[遇见 Deepy](https://wangp.ai/deepy/) · [试玩 10 个生成的应用](https://wangp.ai/deepy/apps/) · [世界模型演示与探索指南](https://wangp.ai/worlds/)

### 在更多硬件上跑更多模型

- **超低显存要求**：部分模型最低只需 **4 GB 显存**。
- **支持老款 N 卡**：GTX 10XX、RTX 20XX 及更新型号均可用。
- **AMD 显卡支持**：支持 RDNA 4、3、3.5 与 2 架构；详见下方安装章节。
- **新 GPU 上的极速体验**：充分利用现代 GPU 加速。
- **完整网页界面**：在易用的浏览器 UI 中生成、管理与复用产出。
- **LoRA 定制**：为每个模型搭配 LoRA，还可复用其他应用里存放的 LoRA。
- **多种量化检查点格式**：支持 int8、fp8、gguf、NV FP4 与 Nunchaku。
- **按架构感知下载**：自动获取最适合你硬件的模型文件。
- **微调模型**：添加你自己的微调/检查点，或你在 Hugging Face、CivitAI 上找到的模型。
- **生成队列**：把视频、图像、音频任务排成队列，稍后回来取。
- **无头模式**：用命令行批量启动图像、视频与音频任务。
- **WanGP API**：为你自己的应用接入生成能力。
- **MCP 接口**：外部 Agent 可访问全部 WanGP 功能，其活动在网页界面中可见。

### 内置创作工具

- **视频、图像、音频、3D 与世界画廊**：浏览生成结果、检视 3D 资产、探索世界、把产出当作新输入复用。
- **可复用设置**：从任意生成结果中提取设置、创建模板并分享。
- **按模型定制的提示词增强器**：依据各模型的语法与偏好优化提示词。
- **输入预处理工具**：蒙版编辑器、背景移除、姿态/深度/光流提取、说话人分离、背景噪声/歌声分离。
- **离线工作流**：生成与 Deepy 全程本地；`--offline` 模式要求文件已下载，阻止自动下载。
- **时间与空间超分**：用 DLSS5、RIFE、FlashVSR、RelayVSR、SeedVR 与 Lanczos 提升产出质量。
- **音频后处理**：用 MMAAudio 生成配乐、用 SeedVC 换声、或为视频混入任意音轨。
- **即装即用的插件**：画廊浏览器、动作设计器、模型/检查点管理器、CivitAI 浏览下载器等。

**WanGP 社区 Discord 服务器（获取帮助、展示你的佳作）：** https://discord.gg/g7efUW9jGV

**在 Twitter/X 关注 DeepBeepMeep 获取最新消息：** https://x.com/deepbeepmeep

**WanGP 官网：** https://wangp.ai/

> [!IMPORTANT]
> **WanGP 本地免费使用，无论在家或在公司。** 官方项目绝不会要求你支付许可证费、订阅或捐赠来在你自己的电脑上运行 WanGP（条款详见许可证）。如果你喜欢 WanGP，欢迎在 GitHub 上点 ⭐ [星标](https://github.com/deepbeepmeep/WanGP)：这能帮更多人找到本项目。
>
> **请只使用官方 GitHub 仓库或 wangp.ai / wan2gp.ai 网站。除非在此明确声明，WanGP 与任何使用 WanGP/Wan2GP 名号的第三方服务无关。**


## 🇨🇳 中文界面：覆盖范围与扩展方式

本分支的中文化由 `shared/i18n.py` 在启动时对 Gradio 组件做一层轻量包装（monkey-patch），词条存放在 `shared/i18n_zh_CN.json`，**不修改上游任何业务逻辑**。默认语言由 `wgp_config.json` 的 `"UI_language": "zh_CN"` 决定，也可以在「配置 → 界面语言（需重启）」里切换。

### 覆盖范围（v20.30 实测）

| 范围 | 状态 |
| --- | --- |
| 主界面与所有插件页签 | 105 / 119 为中文；剩余 14 项是品牌名（LoRAs、3D、MMAudio、PrismAudio、FlashVSR、RelayVSR、SeedVR2、PiD、Python、Deepy） |
| 控件标签 / 提示 / 占位符 | 仅剩 23 条英文，均为品牌名、技术名（Top-p、NAG Tau、NAG Alpha）与占位示例 |
| 按钮文案 | 除队列行由前端 JS 生成的 `Run` 与两个内部隐藏按钮外，全部中文 |
| 下拉 / 单选选项 | 常用选项（视频模式、控制视频、音频来源、保存策略、开关类、比例适配等）已中文；模型名、分辨率、纯数字保持原样 |

### 已知仍为英文的部分（按设计）

- 模型描述长段（随所选模型变化，文本位于模型定义模块内，未纳入词表）。
- 状态行 `No Model is Loaded / Ready`、`Attention mode … CUDA Graphs ON …`（前端模板拼接的 HTML，Python 侧没有单字符串可命中）。
- Markdown 帮助页、提示词示例，以及 `custom_url_1`、`SKILL.md`、`1024x2048` 这类占位符。

### 实现要点（相对上游新增）

1. **组件构造器包装**：`Button / Textbox / Dropdown / Slider / Radio / Checkbox / UploadButton / DownloadButton / Tab / TabItem / Accordion / Markdown / HTML` 等，外加第三方 `gradio_rangeslider.RangeSlider` 与项目自带的 `HierarchySelector`。
2. **`CHOICE_COMPONENTS`**：只翻译 `(label, value)` 元组里的 label；纯字符串选项原样保留，避免改变提交给后端的值。
3. **`STRING_VALUE_COMPONENTS`**：按钮文案以 `value=` 传入时同样翻译（`Add Mask`、`Load Video` 这类）。
4. **`gr.update()` 包装**：覆盖启动后动态写入的文本，例如 LoRA 预设提示与状态行。
5. **图标前缀剥离**：`✓ Apply`、`💾 Save` 之类保留符号、只翻词。
6. **修复上游 `KeyError: '媒体生成器'`**：`shared/utils/plugins.py` 改为按标签反查插件（`_resolve_plugin_for_label`），并为中文标签注册别名；插件页签在中文界面下不再导致启动失败。

### 追加词条

在 `shared/i18n_zh_CN.json` 里加一行 `"English text": "中文译文"`，保存后重启（或在配置页把语言切成 English 再切回简体中文）即生效；带图标的按钮只需写不含图标的部分。

> 上游更新覆盖 `wgp.py` / `shared/utils/plugins.py` 时，请以「重新合并 i18n 补丁」的方式处理，不要整文件回退成上游版本。

## 📋 目录

- [🚀 快速开始](#-快速开始)
- [📦 安装](#-安装)
- [🎯 使用](#-使用)
- [📚 文档](#-文档)
- [🔗 相关项目](#-相关项目)


## 🔥 最新更新：

## 2026 年 11 月 27 日：WanGP v20.30——只为挑战……

- **MAGI-2 预览版**：在完整 MAGI-2 模型到来之前，先享受最大的开源视频生成选手：**1140 亿参数**、**70 GB 的 NVFP4 transformer 文件**！向 MMGP 的力量低头吧：MAGI-2 只需 **8 GB 显存**即可全速运行……前提是你有 **96 GB 内存**。不过全速不等于快：**100 步**，既没有 CFG 也没有步数蒸馏。

  该模型采用两阶段流程：先生成约 **896×512、12.5 fps、带声音**的 **10 秒预览**，再精修为 **1080p、25 fps**。可分别使用**预览（Preview）**与**精修（Refiner）**模型，或用 **1080p** 模型自动完成两个阶段。

- **Inkling 2 Mini（10–12 GB 显存）**：Deepy Prime 的另一颗大脑，没那么聪明，但在小显存 GPU 上应该更快。在 Deepy 的 **LLM 版本（LLM Version）**下选择新的 **GSQ-RCO Q2_K_XL** 版本。

- **Kandinsky 图像超分器**：一款非常出色的图像放大器，支持 **×2 与 ×4** 放大及可调**创造力（Creativity）**。视频放大器又慢效果又差，所以没进这个版本。

- **LingBot-Map 2**：用仅 **2 GB 显存**从照片或视频重建带颜色的 **3D 场景与相机路径**。请提供静态场景至少**八张有重叠的视图**。

- **H3 Refiner**：**画质（Quality）**里新的**自我精修（Self Refiner）**能通过精修选定步骤来改善构图与运动、减少闪烁。自动模式会让去噪时间增加约 **50–80%**。需要 **Euler** 且**不跳步**；少步模型上请调低**强度（Strength）**以获得更温和的变化。

- **ABot-World**：**Iris 5B** 把起始图片与场景描述变成可交互的世界。用键盘**行走、环顾、跳跃、疾跑或下蹲**，并通过文字触发事件。可选的角色视图帮助保持角色身份。保存世界，稍后继续探索。

  对于**可选角色视图**，请上传**同一角色同一装束**的多张独立图片（最多五张），顺序为：**头部特写**（正面、露肩、整个头部可见），然后是**全身正面、左侧、右侧与背面**。可以在任意视图后停止，但不要跳过位置。方形裁剪效果最佳；背景不限。角色应已出现在**起始图片**中，且位置与相机角度符合预期。

## 2026 年 11 月 26 日：WanGP v20.21——生成一刻也不等

- **更快的 WanGP 启动**：WanGP 启动速度应快一倍

- **生成间隔更短**：两次生成之间未变更的 LoRA 保持驻留内存，输出视频可在开始新生成时异步保存，N 卡硬件编码加速 h264/h265 视频保存。感谢 *@space3* 的建议。

- **维护工具**：**配置→性能**里可清空 Triton 缓存（有时能解决性能问题），**配置→输出→Gradio 媒体缓存**可清除临时 gradio 文件，感谢 *@JedsDeadBaby* 的原始插件

- **Sensenova u1.6**：**最好的信息图生成器**升级了。包含可选的**自我修正（Self Correcting）**工具，会自动修复拼写或排版错误。注意：为获得最佳速度，修正工具需要内存配置 0/1/3

- **Inkling 2 Mini 提速**：最多快 50%

- **Qwen3.8 27B - Bonsai 2.5**：Deepy Prime 用的最小 Qwen 3.8 升级了，现在更聪明，且仍只需 8 GB 显存即可运行

- **SparseGP**：新的内核仓库取代 SpargeAttn，将集合 WanGP 用到的所有优化 CUDA 与 HIP 内核，包括 **SpargeAttn** 与 **Sol3**。

- **Sol3**：画质改进且支持所有模型，**提速 10-20%**，在极高分辨率或长视频上收益可能更大。安装 **SparseGP** 以使用优化 CUDA 内核。

- **Ming Image 0.2**：号称新的最佳图像生成器，同时支持自然语言提示词与结构化 **JSON 提示词**。用**提示词助手（Prompt Helper）**或**提示词增强器（Prompt Enhancer）**来构建 JSON 提示词。

## 2026 年 11 月 22 日：WanGP v20.12——推向极限……再往前一点

- **pi-H3（可选 DWD）**：新的 H3 FL2VA 变体，**2 或 4 步**，号称最快。**pi-H3 DWD** 在最后一步直接画出画面，即**无解码器解码（Decoding Without a Decoder）**。2 步适合快速试验，4 步细节更丰富。新的 **pi-H3 FL2VA 2 步 / 4 步**加速配置把同样的步数带给标准与 Pruned FL2VA 模型，同时保留常规视频解码器。

- **极限分块器：再挤一点显存**：低显存 GPU 上若普通分块不够用，**自动（Auto）**现在可为支持的模型切换到**极限（Extreme）**模式。它处理更小的块以进一步压低显存峰值，代价是速度（慢 10-30%）。但仍比溢出到内存快得多。有了极限分块器，**H3 1080 15 秒现在只需 5.9 GB 显存！**

- **SageGP**：新的内核 wheel，可直接替换 Sage2/Sage3。RTX 50XX 用户在 *配置→性能* 有三种注意力选择：**sage2 gp** 达到 SageAttention 2 级精度并**提速 10%**，**sage3 gp** 达到 sage 3 的速度但**精度翻倍**，**sage 2/3 自适应 gp** 按当前内容平衡速度与精度。**首个去噪步精确运行（Run the First Denoising Step in Precise）**默认开启，有助于保持构图稳定。为 PyTorch 2.10 环境安装 **SageGP 1.0.2**；自适应与 sage3 模式还需 **Triton 3.6+**。[安装与模式指南](docs/INSTALLATION.md#sagegp-attention-modes-rtx-50xx)。RTX20xx / RTX30xx / RTX40xx 上也会被 WanGP Manager 安装。这些 GPU 虽无提速或精度收益，但它包含极限分块器所需的额外内核。

- **Inkling 2 Mini 加入 Deepy**：为 **Deepy Zero、Deepy Prime 与提示词增强器**新增一个**无审查 LLM**。在 *配置→Deepy / 提示词增强器* 中选择 **Inkling 2 Mini VL Uncensored**。检查点需要 20GB，但可在 10-16GB 显存显卡上以速度为代价运行。可选的 **DSpark** 投机解码增加约 1 GB 显存；**Token 数（Number of Tokens）**设为**自动（Auto）**时会自动调整前瞻预测的 token 数。Mini 之名，成年食量。

### Showrunner：摄影机不停转

- **承接上一镜头的拍摄**：选择一个镜头的**起止画面**、从相邻镜头取一帧，或**接着上一个镜头拍（Go on from the shot before it）**以延续其运动与声音。共享帧会从新镜头中剔除，避免重复重叠。带结束画面的长镜头可**拆分（Split）**为相连镜头。可选项取决于视频模型，且 Showrunner 会在相邻镜头或剪辑发生改动、相连镜头需要重渲染时给出标记。

- **「然后呢……」**：在 Showrunner 完成当前任务时，用 **Send 旁的时钟按钮**或 **Ctrl+Enter** 把下一个请求排入队列。请求在成功完成后按序执行；暂停、停止或出错后保持等待。

- 成品上的**超分此版本（Upscale this version）**：使用已启用的超分器为完成的剪辑生成更大版本。**歌词作字幕（Lyrics as subtitles）**改为独立的、**默认关闭**的选项，用于播放歌曲的剪辑；口语对白与旁白仍会自动生成字幕。[Showrunner 指南](docs/SHOWRUNNER.md)。


## 2026 年 11 月 17 日：WanGP v20.00——显存内存低到测不出来！

- **更省显存，再进一步！** 以为显存占用已经没法更低了？取代注意力头拆分器的新**智能输入分块器（Smart Inputs Chunker）**让你只用 **8 GB 显存**就能生成 **15 秒 1080p 的 H3 视频**！最棒的是，最坏情况下生成时间只多 **1-2%**。在 *配置→性能→智能输入分块器* 里选**自动（Auto）**，即可只在显存吃紧时才分块。

- **VAE 内存/显存缩减**：小显存 GPU 免费获得画质升级。VAE 解码器现在能在同样内存预算里用更大的瓦片，提升输出质量。WanGP 自动选择放得下的最大瓦片，整帧放得下时则直接跳过瓦片化。在 *配置→显存管理→VAE 瓦片（VAE Tiling）* 里选**自动（Auto）**，或设定固定的显存占比。附带福利：包括 LTX-2.x 在内的部分 VAE 解码器获得**额外 10-20% 提速**。请用[安装指南](docs/INSTALLATION.md#wgpkernels-installation)安装 *WGPKernels 1.5.1*。

- **无限滑动窗口**：内存不足？跟 **3000 帧上限**说再见！视频想续多长就续多长——**内存占用随视频增长保持恒定**。每个新窗口直接追加，无需重新编码之前的窗口。

- **LongCat Avatar 1.6**：把无限滑动窗口用于**一到两人**的说话头视频。用语音驱动参考图，生成数分钟视频且画质衰减很小。所有 LongCat 模型还新增可选的 **KV 缓存**加速器；配合蒸馏模型，几分钟即可生成数秒视频。

- **RMBG 3.0**：**4 步生成精细灰度 alpha 蒙版**，保留抠图与合成所需的精细细节、软边缘与半透明。在 Fibo 2.0 家族下选 **Fibo 2 > RMBG-3.0**，提供参考图并使用默认提示词。

- **ZONOS3 Mini**：**43 种语言**的快速且富有表现力的语音，**27 个内置音色**，或用一段短录音克隆声音。用语音预设与 `[happy]`、`[whisper]` 等标记塑造表达，调整声音特征，或创作最多**三位说话人**的对话。小模型生成语音远快于实时。

- **背景移除器**：在 *配置→扩展→图像预处理器* 里从 **U²-Net**、**BiRefNet General** 与 **Bria RMBG-2.0** 中选择。U²-Net 更快、更省内存；另两个在精细边缘与困难抠图上更好。你的选择会应用于参考图清理。

- **Deepy 技能（Skills）**：教 **Deepy Prime** 可复用的工作流，从你偏爱的角色三视图排版到视频完成前的检查项。导入 `SKILL.md` 文件或技能 ZIP，然后在 *配置→Deepy / 提示词增强器→技能* 里读取、编辑或删除。也可以让 Prime 把成功的方法保存为技能。Prime 按需读取匹配的技能，接入的 MCP Agent 也能使用同样的技能。

- **H3 Ref2VA：换人与控制视频注入**：选择 **BFS Character Swap v1.1（对齐引导）**预设，用**参考图**中的角色替换**控制视频**里的主角，保留场景、运镜与表演。新的**对齐引导**流程用每帧控制视频引导对应的输出帧，并配备为此模式训练的 LoRA。

## 2026 年 11 月 12 日：WanGP v19.292——附赠曲目
- **Qwen Image 2.1 Viggle 换图**：Qwen Image 2.1 变体，也是 **Showrunner 为 Viggle Remake 换角色时的默认画面绘制器**。**6 步**替换一个或多个人物，保留其姿态、表情与画面构图。先加**源画面**，再为每人提供一张**角色设定图**；画面宽高比保持在约 **1 百万像素**。结果可能略偏暗。

- **H3 HyperFlow LoRA**：用新的 **HyperFlow Ref2VA 8 步**加速配置，为标准与 Pruned **Ref2VA** 模型带来 **8 步**生成。

- **H3 Regenerate 2K IC**：相比上一版会虚构细节、改变人脸的 Regenerate，**身份保留更好、幻觉细节更少**。IC 用草稿本身作参考来补充细节，同时保住身份、口型与构图及原音轨。**额外 3 步**收尾至最高 **2560x1440**：HyperFlow Flash Ref2VA 上 **6 + 3**，或走 **Ref2VA 预设** **8 + 3**；分块降低了内存占用，且效果比以前好得多。

- **H3 LoRA 兼容性**：改进了 Pruned 模型合并版上的 LoRA 加载，修复了 **DaSiWa GXS v5** 上 **Neat Prime** 等适配器被拒绝的问题。

- **H3 DMAD 加速器**：在 FL2VA 与 Ref2VA 上**4 或 8 步**生成带声视频：4 求快、8 求质。配置会自动应用匹配的 LoRA 与设置。新 **DMAD Re-noise** 采样器还支持 **H3 Turbo Neat Prime**。

- **官方 H3-Image**：MiniMax 自家的图像模型，文生图，或编辑、组合最多 **16 张参考图**，**6 步**完成。在约 **16 百万像素**与详细描述下表现最佳；专用提示词增强器帮助扩写简短需求。可选完整 **33B** 或 **Pruned 20B**——后者下载更小、加载更快且图像几乎一致。H3-Image 似乎是 Viggle 的**最佳换图器**。

- **H3-Image：pDMD + LoRA**：**2 步**求快或 **4 步**求更锐的细节。两步去噪耗时不到常规六步的一半；实测 4 MP 图像整体快约 **25%**。H3-Image 现在共享 H3 的 LoRA 列表，可以试试视频风格、写实与角色 LoRA，但效果可能更弱或不同。

- **Qwen3.8 27B 上更快的 Deepy 与提示词增强器**：装好 **GGUF 内核 1.0.30** 后，Deepy 写回答、调工具、读图读视频都更快且质量不减：**Q3 与 Q2 检查点最多快 19%**，**Q4** 约快 **4%**。新的可选项**更快上下文读取（Faster Context Reading）**让 Deepy 读取工具结果、文档与恢复的对话**最多快一倍**，读取期间约占 140 MB 显存。

- **Showrunner：选择谁来唱**：让演员或提供的声音样本来演唱上传或生成的歌，包括**二重唱的两个声音**。对现有歌曲用**换声（Change the voice）**，或在作曲前用**演唱者（Sung by）**。音乐、歌词与时机不变，已有镜头的口型同步不受影响。需要在**配置→扩展**里启用 **SeedVC v1.0 Singing**。

- **低内存续接视频与后期处理**：扩展或后处理长视频不再需要整条载入内存。续接视频只读取结尾帧用于生成，每个新窗口直接追加而不重编码之前的窗口；需要转码的源文件只按块处理一次。现已支持 **Lanczos、FlashVSR、SeedVR2、RelayVSR、DLSS 5、LTX-2 超分器与 LTX 2.5 细节精修器**，以及 **RIFE / DLSS 补帧与胶片颗粒**。LTX-2 采用与 Media Flow 相同的窗口处理，超分与细节跨精修窗口对齐携带。HDR 续接、人脸精修与「AI 超分 + 补帧」组合仍需整条视频在内存中。**Media Flow** 依旧最适合超长视频：支持暂停/恢复、按需手动设定块大小、原音轨不经重编码予以保留。


## 2026 年 11 月 8 日：WanGP v19.25——Showrunner 制片与翻拍

- **Viggle Remake**：用**换人（Swap）**重选一个或多个人物，或用**编辑（Edit）**改变物体、背景、天气与光照，同时保留原有运动、运镜、节奏与音轨。提供你的视频、从中挑一到四帧编辑出新样子、以及描述结果的提示词。可选蒙版让改动区之外分毫不动。**720p**、人脸清晰、面向镜头时效果最佳；小人脸与快切仍是难点。

- **Showrunner Viggle Remake**：懒得做 Viggle Remake 的全部准备工作？交给 Showrunner：它切分镜头、逐帧提取并编辑参考帧、检查结果、替你写提示词。审阅准备好的帧，然后让它渲染每个镜头，并按原始节奏与音轨把一切拼回去。

- **Showrunner 草稿 / 终稿**：先以 **480p** 试镜头，确认观感、构图与时机，再花时间做全分辨率渲染。切到**终稿（Final）**即在目标尺寸复用所选镜头的提示词、种子与参考图，无需重新规划。两个版本都保留可对比；口型同步请以最终尺寸判断。

- **Showrunner：更多控制**：把自己的视频或图片拖到**添加镜头（Add a shot）**，把声音拖到镜头上即可配乐。按模型模板保存提示词规则（含风格指令与 LoRA 触发词），跨制作复用。把制作导出为 **ZIP** 备份，或在另一台 WanGP 中打开，包含镜头、媒体、版本与导出。

- **LoRA 提速**：LoRA 在每个生成步都增加开销，使用它们伴随速度惩罚。新优化把这部分额外去噪时间降到约 10%。

- **RelayVSR**：新的快速超分器，适用于真实与生成的图像及视频，有原版 **×4 模型**与 **LightX2V 原生 ×2 版**。≤2 倍放大默认用 X2，比用 ×4 模型做同样倍数更省内存且快一倍多。长视频所需的工作内存不比短片多。

- **FlashVSR**：超分更省时，实测 FlashVSR+ Turbo **去噪快约 30%**。

- **TaoMate-FVSR 人脸精修**：锐化最多五张人脸的唇、齿、肤与眼，可选音轨引导口型。特写效果最佳；口部动作可能改变。生成后或通过**后期处理（Late Post Processing）**使用，无需提示词，且不改动周围画面。见[精修器对比](docs/PROCESSING.md#face-refinement)。

- **NitroFusion2 Z-Image Turbo**：**1 到 4 步**生成图像，默认 **2 步**，提示词与构图试验更快。选一个**加速器（Accelerator）**配置自动套用匹配设置。内存占用与 Z-Image Turbo 相同，并共享其 LoRA 目录。

- **H3 HyperFlow Flash**：**4、6 或 8 步**生成带声视频，支持文生、起止帧或参考图。更小的 **14B** 模型更省内存；默认 6 步下，去噪耗时比 8 步 PDD 少约三分之一。支持匹配的 H3 LoRA，但效果可能偏弱。

- **H3 Image：pDMD + Regenerate**：pDMD 下**2 或 4 步**生成与编辑图像：2 步比常规 8 步**快约 2.5 倍**，4 步细节更丰富、文字更好。2 步或 8 步草稿后加**Regenerate 2K 细节（Regenerate 2K Detail）**，全分辨率三步细节收尾；人脸可能改变。

- **Singularity V1.3 + LoRA**：**Pruned 20B** 版本加入 H3 阵营，给偏爱其画风的人。匹配的 Ref2VA LoRA（含 Turbo 加速器）现在能加载到 V1.3 与此前拒绝它们的 WAS V2 r2 重打包上。

- **WanGP Manager 0.1.15**：总览页新增**更新 WanGP（Update WanGP）**快捷入口，直达升级到最新版并展示相对你版本的变更摘要。Manager 也会提示自身更新；**Open in App** 现支持把文件拖入 WanGP 及在其页面内移动条目（含 Showrunner）。

## 2026 年 11 月 4 日：WanGP v19.14——演出必须继续

### Showrunner 0.2.1
  - **保持不变的场景**：厨房或驾驶舱不再镜头之间变形。Showrunner 为每个反复出现的场景生成一张图并在其中拍摄，或使用你自己的照片。
  - **只改错处，保留其余**：在有问题的镜头上暂停或选中镜头，说该改什么，或按 **+** 插入镜头。只有那处变化；可与前一版本对比，一键回退。大改动（换演员、换歌）在聊天里一句话的事。
  - **声音与歌曲保持连贯**：每个声音都对照演员卡校验、每行台词对照其声音校验，男人不会像女人、声音不会中途变调。非真唱的台词在任何镜头依赖它之前就被发现，字幕跟随演唱，音乐视频里插入镜头后，后续镜头保持与歌曲同步。
  - **深度审查（Deep Review）**：一键用剧本衡量完成版（文字、字幕、声音、口型、声画），随后 Showrunner 逐镜检查。每条发现都标明位置与问题，一键跳到修复窗口。
  - **每一步更快更清晰**：刚操作过的制作再提新请求秒开，面板实时显示 Showrunner 正在做什么，静音镜头播放完整视频，版本对比带进度条可跳到任意时刻。设置里开启**显示 Deepy 标签页**可跟随 Deepy 的思路与每一步。
  - **让视频模型开口**：在 Brief 里把**声音（Voices）**设为**来自视频模型（From the video model）**，或直接吩咐 Showrunner，MiniMax H3 就用自己的声音念台词，无需事先录音、无需语音模型。时间线上的**统一音量（Even voices）**把每个镜头拉到同一电平再导出。声音可能镜头间变化、take 可能改词添词，请逐个监听：最适合短片。
  - **长镜头与手工排镜**：给 Brief 一个**镜头时长（Shot length）**区间（如 8 到 15 秒），摆脱惯常的 5 秒镜头。**立即渲染（Render now）**按你写的内容出镜头，无需语言模型与 Showrunner，纯手工也能做整部制作，甚至没有 Deepy Prime 也行。

### 3D

- **Qwen3.5 GLB 3D Coder 4B** 把描述与可选参考图变成低多边形游戏资产。要求生成动画即可导出带动画的 GLB；开启**保存 Three.js 源码（Save Three.js Source）**保留可编辑场景。
- **Pixal3D 多视角塑形（Multi-View Shape）** 用前、右、后、左四视图构建网格。按序上传四张图，或一张水平转体图。
- **Pixal3D 原生纹理（Native Texture）** 用一张图或四视图为新建或已有网格绘制 PBR 材质。
- **Speridlabs Idol** 为 TripoSplat 带来新权重。把物体的单张照片或渲染图变成 3D 高斯泼溅，可在画廊中旋转查看或导出为 PLY。选**照片（Photograph）**可用更宽裁剪。

### WanGP Manager 0.1.14

- **更少重装的更新**：当 Python 环境仍适配新版本与插件时予以保留。
- **释放磁盘空间**：在**更新 WanGP → 已保存版本与回滚**下删除旧回滚版本。
- **更可靠的启动**：许多插件不再导致启动失败；万一失败，控制台会说明原因。

[下载](https://github.com/deepbeepmeep/WanGP/releases/latest/download/WanGPManager.exe)并选择**原地更新（Update in place）**。

### 其他
- **H3 Image**：Pruna AI 的 [P-H3-Image](https://huggingface.co/PrunaAI/P-H3-Image) 把 MiniMax H3 变成图像模型：**8 步无引导生成 8 百万像素静态图**，文生图或最多 8 张输入图编辑。选 **MiniMax H3 → P-H3-Image 8-Step 20B**。
- **H3 蒸馏文本编码器**：在 H3 模型的**文本编码器（Text Encoder）**下选**蒸馏 Qwen3-VL-4B（Distilled Qwen3-VL-4B）**，INT8 下**约 5 GB 替代 27 GB**，编码时间约减半。

## 2026 年 10 月 30 日：WanGP v19.02——福利多到接不住

- **Showrunner**：从一份简报到最长十分钟的成品：MV、短片、广告、预告片或配图故事。Deepy Prime 化身你的制片人：规划每个镜头、选角、拍摄、自检样片、重拍失败镜头并组装成片（[Showrunner 指南](docs/SHOWRUNNER.md)）。
  - **从头到尾同一班人马**：数十个镜头间人脸、装束与声音保持一致，含换装；长制作还会生成标题与章节卡。
  - **按歌曲剪辑 MV**：镜头跟随段落与节拍，歌手对口型。还没有歌？Showrunner 作一首。
  - **你始终是导演**：生成任何视频前先审方案，批准或要求重拍、加图加声，随时用大白话要求修改。每次改动（你的或 Showrunner 的）都可撤销。
  - **即时剪辑**：时间线免渲染即播；字幕直接绘制在画面上，永远清晰无错字。
  - **保留每个版本**：并排对比版本、回退到某一版或分叉成新制作。导出自带字幕与均衡音轨。
  - **配合你的模型**：Showrunner 使用 Deepy 的模板（含你自己的），还能暂停让 GPU 去干别的活。需要 Deepy Prime（本地模型或远程 Agent）。

- **Nemotron 转录**：离线把语音变文字，且省显存：谁在什么时候说了什么（最多八个说话人，即便互相抢话）、每词时间戳、字幕、与英语互译；支持 40 种语言、最长一小时的录音。推荐 **Q4 Experts**（32 GB 内存）版本。
  - **音频或视频**：转录音频文件或视频的音轨。
  - **录音中跳转**：转录文本显示在音频画廊播放器下方，可按文本或按说话人时间线查看；点一句或一轮即从该处播放。
  - **带字幕视频**：取回带转录或翻译字幕的视频，用视频画廊的新 **CC** 按钮显示/隐藏。
  - **你的名字与用词**：给说话人命名、指定名字与行话的拼写、保留每声犹豫或取净文本，按轮或按词计时；翻译同样可计时并做成字幕。
  - **Deepy Prime**：在**配置→提示词增强器 / Deepy→转录**里选好 Nemotron 模型后，直接向它要说话人标注的转录、翻译或带字幕视频。

- **WanGP Manager（实验性，Windows）**：[下载官方应用](https://github.com/deepbeepmeep/WanGP/releases/latest/download/WanGPManager.exe)，引导式安装会自动选择推荐 GPU 配置、代你安装 Python 与依赖。\
  管理多个安装、更新其依赖与推荐内核、尝试旧版 WanGP 或从保存版本恢复源码与环境。\
  在独立应用窗口或浏览器中启动 WanGP；添加已有的 Conda、uv 或 venv 安装，更新其依赖并保留回滚检查点。

- **焕新 UI**：
  - **应用栏**：应用并排显示图标与名称；右侧图标打开**配置**、**应用与插件管理器**与**信息**（指南与关于合一）。
  - **全屏应用**：Media Flow 与 Showrunner 全屏打开，也可从 `/media-flow/` 与 `/showrunner/` 直达；**WanGP**带你回到原处。
  - **Media Flow**：重新设计为应用，控件自带帮助，并内置[指南](docs/MEDIA_FLOW.md)。

## 2026 年 10 月 29 日：WanGP v18.888——来玩吗？

- **Deepy Prime 现在能造应用**：把一个想法变成游戏、互动故事、音乐玩具或可探索的 3D 场景，图像、视频、声音与 3D 素材由 WanGP 的生成模型产出。在聊天里游玩、在新的**应用画廊**保存创作、保留进度、以 `.wgpapp` 文件分享。Deepy 能在后续对话里持续改进应用，包括别人分享给你的。此开发预览默认关闭：在**配置→提示词增强器 / Deepy→Python** 里启用**Python 沙箱（Python Sandbox）**、把**应用开发（高级）**设为 **Web 应用（Web Apps）**后保存。见[应用指南](docs/APPS.md)。

- **3D 模型按意图归类**：从**创建（Create）、纹理（Texture）、精修（Refine）、拆分（Split）、动画（Animate）或重建（Reconstruct）**入手，再为该任务选模型。塑形与纹理现已分开：可用预设一次完成两步，可选先加新的 **Hi3D** 精修，再由新的 **SUPRA-Tex**、**Hunyuan3D 2.1 Paint** 或 **TRELLIS.2 Texture** 上色。已有网格可在 3D 画廊用**转为输入网格（To Input Mesh）**直达对应工具。见[3D 模型指南](docs/MODELS.md#3d-models)。

- **H3 Regenerate 高分辨率视频**：选 **H3 Regenerate 2K 2 Phases** 预设，先低分辨率出一遍，再在所选输出分辨率上做新的三步精修。增强细节的同时保留第一遍的音轨。旧流程仍可用 **H3 Original 2 Phases**；**H3 Vanilla 1 Phase（Reset）**回到单遍生成。

- **H3 Pika**：**六步取代原版 H3 的 50 步**，按 [Pika 的评测](https://pika.art/blog/pika-h3-flex-research)，在美感、解剖、提示词遵循与音质上均有提升。选 **Pika H3 Flex FL2VA / Ref2VA 6 Steps** 加速配置。

- **H3 Singularity**：据[作者](https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity)称，比原版 H3 **动作更清晰、远脸更锐、皮肤油光更少**。Singularity V2 专注战斗、魔法特效与更强的提示词/风格控制。有 **33B** 与 **Pruned 20B** 两种。

- **内存吃紧时腾出空间**：WanGP 自动回收闲置模型占用的内存，让给正在干活的模型。Windows 上还会释放加载后遗留的检查点缓存数据，在多个生成与助手模型共用一台 PC 时缓解内存压力。


- **自定义 Sigma**：可为 H3、LTX2 与 Wan 自选*去噪 Sigma（Denoising Sigmas）*

*用 Deepy 制作的故事、节奏游戏与 3D 冒险。[畅玩全部 10 个演示并下载其 .wgpapp 文件](https://wangp.ai/deepy/apps/)。*

## 2026 年 10 月 27 日：WanGP v18.84——世界生成器

### 新的世界生成器
创造一个世界，然后在新的**世界（Worlds）画廊**里用键盘走进去。保存你的探索以备续游、把旅程录成视频、或截取画面用于下一次生成。你不需要 24 GB 的显卡：**8 GB 即可上手**，且得益于 **MMGPv4** 几乎**零速度代价**。但别指望奇迹：接近实时的探索取决于模型与够新够快的 GPU。

- **Hy-Nomas 8B** 从文字描述出发，记住先前画面，帮助保持场景与角色的一致。四处行走、转动视角，或输入诸如"狐狸坐下了"的事件。可设定记忆多少历史，并用生成质量换更快的移动。

- **EVOKE Turbo 14B** 从一张图出发，记忆场景深度，帮你回来时地方还是那个地方。适合在 **640×384** 探索街道、风景与室内，但每步移动的生成耗时较长。

### 例行更新
- **H3 PTD RefAsymOPD**：又一个**高质量 PDD 8 步**，诀窍是每步应用不同的 LoRA（代价是额外 11 GB 内存）
- **H3 LoRA 加速器**：新的 **FL2V v1.3 / v1.1** 与 **Ref2V v1.0 / v1.1** 加速器。
- **两个 MOSS 图像编辑器**：**Edit SFT** 改服装、背景、光照或风格，可组合最多**四张有序参考**。**Edit HQ v4** 专注单图局部修改、保留周围细节；多图组合能力有限。
- **快速量化 KV 缓存**：**MOSS Image Edit**、**Qwen Image 2.1** 与 **Wan Animate 2** 现已支持量化 KV 缓存，令基于图像或视频参考的生成大幅提速，即便在**内存配置 4 与 5** 下。
- **更多提速与省显存**：按[安装指南](docs/INSTALLATION.md)更新 **WGPKernels 到 1.4.3**、**GGUF 内核到 1.0.30**。

### Deepy Prime——双倍上下文，更多创作方式

得益于新的 **Q4 KV 缓存**，Deepy Prime 能在同样显存预算里装下**约两倍上下文**，或在当前上下文长度下更省显存。

Deepy Prime——你内置的私人助理——现在可以：

- **联网搜索**事实与视觉参考、读取网页、下载素材。联网可选且默认关闭；无需搜索 API Key。
- **查找并安装兼容 LoRA**：在 Civitai 与 Hugging Face 上按你选的风格或效果。Civitai 下载需要你的 API Key。
- **用 Python 创作**：在受限沙箱里做精确字版、画图表、拼贴片、写定时字幕、做动画标题与程序化 3D 道具。
- **批量自动化**图像检视、转录与生成，中间步骤不灌进对话。
- **生成 3D 资产与世界**，或按移动指令续接保存过的世界再亲自探索。
- **在聊天里跑 Media Flow**：修复、外扩、超分或平滑长视频与整个文件夹，批次可断点续跑、原音轨保留。


## 2026 年 10 月 21 日：WanGP v18.21——不落下任何一块 GPU

- **配置 0——更少内存更多速度（实验性）**：全新全自动模式。WanGP 把快速预留内存与闲置显存让给当前运行的模型，随后把这些资源交给下一个任务。低内存 PC 上切换大模型友好得多。高端 PC 手动选配置可能仍更优。

- **RTX 20XX 重获新生**：老 RTX 卡受益于新的 **WGPKernels 1.3.0**（见 *docs/INSTALLATION.md*）与更快的本地语言模型处理。LTX-2.5 图像与视频 VAE 编码、解码与超分实测**快 4.8–6.8 倍**，把痛不欲生的任务变成可用的流程。

- **全线优化**：众多图像、视频、3D、语音与音乐模型提速最高 **10%**，且略省显存。

- **更快的 Deepy、提示词增强器、语音与音乐**：WanGP 自动选择你的 GPU 支持的最佳加速。语言模型太大装不下显存时，CPU 可处理留在内存里的部分、GPU 处理其余——通常让回答快约一倍。例如 RTX 2080 Ti 上用 **Qwen 3.8 Bonsai** 跑 **Deepy Prime** 可达 **60 token/s**。

- **MiniMax H3 FastH3 Omni**：RTX 30XX 或更新上，这个 H3 变体结合 **PDD** 流程的质量与 **VSA** 稀疏注意力。最棒的是它是 **omni** 模型，**FL2VA** 与 **Ref2VA** 工作流都应好用，所以放在 Ref2VA 分区。另有 **NVFP4** 变体，有望让 RTX 5090 接近实时生成。

- **更灵活的 H3 两遍生成**：第二遍有独立的**第二阶段步数（Phase 2 Steps）**，并可用你选的 LoRA 加速器而非自动 Turbo LoRA。在 **LoRA 系数（LoRAs Multipliers）**里把加速器系数放在 `|` 前：例如 `1;0.6 |` 表示阶段 1 用所选加速器强度 1、阶段 2 强度 0.6。`1;0 |` 则把它挡在阶段 2 之外、保留自动 Turbo LoRA。

- **Fibo 2.0**：排名**最佳开源图像生成器**，还可用最多**四张参考**进行编辑，或替换蒙版区域。**Edit Turbo** 仅四步完成编辑。提示词可为简单描述或结构化说明，渲染指定文字有额外辅助。

- **FlashVSR+ Turbo**：新的 FlashVSR 模型，高分辨率下恢复更丰富的细节且更快。支持图像与视频，**1× 精修到 4× 超分**。在**配置→扩展→FlashVSR 空间超分→模型**下选择。

- **实用补充与修复**：`--offline` 阻止一切下载并明确报告缺失文件。Linux DLSS 帧生成 ×2 更易安装；修复多个音频模型兼容问题。



完整变更日志见：**[Changelog](docs/CHANGELOG.md)**


## 🚀 快速开始

从下面选择一种引导式安装方式。

1. **[Bat/SH 脚本](#一键-batsh-脚本自动安装)** —— 用自带脚本安装与维护 WanGP。
2. **[Pinokio](#一键安装器)** —— 使用 Pinokio 里的社区安装器。
3. **[WanGP Manager（实验性，Windows）](#wangp-manager实验性windows)** —— 官方实验性 Windows 应用，引导安装、启动、更新与回滚。

手动安装说明见这些选项之后。

### 一键 Bat/SH 脚本自动安装：

Windows（`.bat`）与 Linux/macOS（`.sh`）的一键自动脚本让安装、环境管理与更新尽可能顺滑。脚本不仅安装 WanGP，还会安装适合你配置的最佳加速内核（Triton、Sage、Flash、GGuf、Lightx2v、Nunchaku）。

*👉 **Windows 用户：**双击 `.bat` 文件。**Linux 用户：**在终端运行 `.sh` 文件。*

#### 1️⃣ 安装（`scripts\install.bat` | `scripts/install.sh`）

**选择安装类型**
- **自动安装（Auto Install）**
- **手动安装（Manual Install）**

**手动安装（Manual Install）**

选择手动安装后，将引导你完成：

1. **选择包管理器**
2. **为环境命名**
3. **选择安装模式**

#### 2️⃣ 启动应用（`scripts\run.bat` | `scripts/run.sh`）
安装完成后，用此脚本启动应用。它会用你的活动环境运行 WAN2GP。

*   **⚙️ 自定义启动参数（`args.txt`）**
    *   想给启动器传额外命令行参数（如启用高级 UI 或自动打开浏览器），在 `scripts` 文件夹里创建一个 `args.txt` 文件。
    *   **`args.txt` 示例：**
        ```text
        --advanced --open-browser
        ```

#### 3️⃣ 更新与升级（`scripts\update.bat` | `scripts/update.sh`）
用此脚本获取 WAN2GP 的最新更新并升级依赖。
* **1. 更新（Update）：**从 GitHub 拉取最新代码并更新 requirements。
* **2. 升级（Upgrade）：**手动逐个升级重型后端组件（如 PyTorch、Triton、Sage Attention）。

Triton 推荐版本跟随你的 GPU 与所选 PyTorch：RTX 30XX 或更新配 PyTorch 2.7 用 **3.3.x**、配 **2.10 用 3.6.x**；RTX 20XX 用 **3.2.x**；AMD 上 PyTorch 2.13 配 **3.7.x**。装了旧版 Triton 请用**升级**修正；仅**更新**不会改动它。

#### 4️⃣ 管理环境（`scripts\manage.bat` | `scripts/manage.sh`）
用此脚本安全地管理与切换沙盒环境。

* **示例场景 1：迁移已有环境**
    * 如果你有一个用得好好的 `venv` 文件夹，想配合一键脚本使用：运行 `manage.bat` 并选择**添加现有环境（Add Existing Environment）**。
    * 粘贴文件夹路径（如 `C:\WAN2GP\venv`）、选择类型 `venv`，然后用**设为活动环境（Set Active Environment）**将其设为默认。之后 `run.bat` 与 `update.bat` 就会作用于你的现有环境。

* **示例场景 2：试验新配置**
    * 假设你有个 `env_stable` 环境很好用，但想试验不同组件。运行 `install.bat`、创建一个名为 `env_testing` 的*新*环境并选择**手动选择（Manual Selection）**。**自动选择（Autoselect）**会安装你 GPU 的推荐全家桶。
    * 如果试验环境坏了，打开 `manage.bat`、选择**设为活动环境**切回 `env_stable` 即可。立刻满血复活。

---

### 一键安装器

在 [Pinokio](https://pinokio.computer/) 中使用 **Morpheus** 的 *wan2gp* 或 *wan2gp-amd* 社区脚本。

### WanGP Manager（实验性，Windows）

**WanGP Manager 是实验性 Windows x64 应用。** 它引导你选择安装文件夹、WanGP 版本与检测到的 GPU 的推荐配置，代你安装 Python 与依赖，然后让你在独立应用窗口或浏览器中启动 WanGP。还可以更新受管安装、尝试旧版构建或回滚到保存的版本。

**下载：**[WanGPManager.exe](https://github.com/deepbeepmeep/WanGP/releases/latest/download/WanGPManager.exe)。此永久链接下载最新 Manager 版本。

运行 `WanGPManager.exe`、打开 Manager 并按**安装/添加（Install / Add）**走。已有 WanGP？选择顶部的**使用现有安装（Use existing installation）**，浏览到其文件夹，让 Manager 检测其保存的 `env_uv` 或 venv 环境；也可以选择 Conda 环境。注册不会改动你的包。然后选择**更新 WanGP → 准备最新更新（Prepare latest update）**，查看结果后确认**更新 WanGP**。无需新装 WanGP。现有安装的更新需要 Git checkout 与 Conda 或虚拟环境。

更新 **Manager 本身**：下载同一个安装器，关闭 Manager 后运行。升级默认勾选**原地更新（Update in place）**，会保留你的安装列表与偏好，无需先卸载。**偏好→检查 Manager 更新（Check for Manager updates）**可检查更新的安装器。

默认选择官方 [WanGP 仓库](https://github.com/deepbeepmeep/WanGP)。模型下载、生成与 Deepy 都在 WanGP 的网页界面里进行。要复用已有检查点，请在 WanGP 的配置里添加你的全部检查点文件夹。

### 手动安装：（RTX20xx - RTX50xx）

> 💡 想要中文界面请克隆本仓库（WANGP-CN）；如需原版（无中文界面），把克隆地址换成 `https://github.com/deepbeepmeep/Wan2GP.git` 即可。

```bash
git clone https://github.com/zkzkq/WANGP-CN.git
cd WANGP-CN
conda create -n wan2gp python=3.11.14
conda activate wan2gp
pip install torch==2.10.0 torchvision==0.25.0 torchaudio==2.10.0 --index-url https://download.pytorch.org/whl/cu130
pip install -r requirements.txt
```

Windows 上还需在同一环境安装 Triton，命令按 GPU 与 PyTorch 选择：

| GPU | PyTorch | 命令 |
| --- | --- | --- |
| RTX 30XX - RTX 50XX | 2.10（推荐） | `python -m pip install -U "triton-windows>=3.6,<3.7"` |
| RTX 30XX - RTX 50XX | 2.7 / 2.7.1 | `python -m pip install -U "triton-windows>=3.3,<3.4"` |
| RTX 20XX | 2.7 或 2.10（旧版 Triton 兼容例外） | `python -m pip install -U "triton-windows>=3.2,<3.3"` |

RTX 30XX 或更新上，Triton 3.2 会因缺少 `triton.language.gather` 使 YuE2 的优化 INT8 ConvRot 内核崩溃。请按上表升级 Triton 并重启 WanGP。RTX 20XX 必须留在 3.2 并使用现有的标准 INT8 路径；与新 PyTorch 的兼容性上游不保证。RTX 50XX 用户应使用 PyTorch 2.10 / Triton 3.6，以获得 WanGP 的优化 INT8 与 NV FP4 支持。Linux 通常随 PyTorch 获得配套的 Triton。详见 **[Triton 安装指南](docs/INSTALLATION.md#triton-installation)** 与 RTX 20XX 限制说明。

如需优化注意力，**RTX 20XX 请安装 SageAttention 1.0.6**、**RTX 30XX 或更新请安装 SageAttention 2.2.0**。SageAttention 2 需要 Ampere 及以上 GPU；GTX 10XX 请用 SDPA。Linux 上可从 **[WanGP SageAttention fork](https://github.com/deepbeepmeep/SageAttention/releases/tag/v2.2.0-linux.cg1)** 获取带 CUDA Graph 支持的预编译 wheel。各平台命令见**[安装指南](docs/INSTALLATION.md#sage-attention)**。

### 手动安装：（GTX 10xx）

```bash
git clone https://github.com/zkzkq/WANGP-CN.git
cd WANGP-CN
conda create -n wan2gp python=3.10.9
conda activate wan2gp
pip install torch==2.7.1 torchvision==0.22.1 torchaudio==2.7.1 --index-url https://download.pytorch.org/whl/test/cu128
pip install -r requirements.txt
```

#### 运行应用：

```bash
python wgp.py
```
显存吃紧？有个窍门可以多挤出可用显存（视 GPU 不同可省 1 GB 到 5 GB）：*在浏览器里禁用 GPU 使用*。

运行 *scripts/start-chrome-no-gpu.bat* 或 *scripts/start-chrome-no-gpu.sh*，以不使用 GPU 的方式启动 Chrome。

初次使用 WanGP？看看 *指南（Guides）* 标签页，那里有一批推荐上手的模型。

**切换中文界面**：在 *配置（Configuration）→ 常规（General）→ 界面语言（UI Language）* 选择「简体中文」，保存后重启 WanGP 即可。

#### Windows：诊断并释放显存

Windows + N 卡仍然显存不足时，在 WanGP 文件夹打开命令提示符，列出占用 GPU 内存的进程：

```cmd
scripts\gpumem.cmd
```

显示各进程显存占用（从高到低）与总 GPU 内存占用。要尝试回收闲置显存：停止生成、激活你的 WanGP Python 环境并运行：

```cmd
scripts\gputrim.cmd
```

Trim 通过短暂施加内存压力，促使 Windows 把闲置的显存分配挪到系统内存，随后释放其分配并显示最新占用。可能短暂卡住 GPU 应用，效果不保证。默认在除 Windows 桌面合成器外还有进程占用超 1 GB 时拒绝执行；请先关闭吃显存的应用再重试。

#### 更新应用（保持当前 python / pytorch 版本）：
WanGP Manager 里用**更新 WanGP → 准备最新更新**，查看结果并确认**更新 WanGP**。其他引导式安装器用其更新功能或自带的更新脚本。

手动安装则进入 WanGP 所在目录执行：
```bash
git pull
conda activate wan2gp
pip install -r requirements.txt
```

> 💡 **跟随上游**：本分支基于上游 [deepbeepmeep/WanGP](https://github.com/deepbeepmeep/WanGP)，可执行 `git remote add upstream https://github.com/deepbeepmeep/WanGP.git && git fetch upstream` 后合并 `upstream/main` 获取上游最新进展。

#### 从 Python 3.10、Pytorch 2.7.1、Cuda 12.8 升级到 Python 3.11、Pytorch 2.10、Cuda 13/13.1（非 GTX10xx 用户）
建议先把旧 conda 环境改名，避免在旧环境里安装不同配置时出岔子。

```bash
conda rename -n wan2gp  old_wan2gp
```

进入 WanGP 所在目录：
```bash
git pull
conda create -n wan2gp python=3.11.9
conda activate wan2gp
pip install torch==2.10.0 torchvision==0.25.0 torchaudio==2.10.0 --index-url https://download.pytorch.org/whl/cu130
pip install -r requirements.txt
```

完成后需要重装 *Sage Attention*、*Triton*、*Flash Attention*。查阅 **[安装指南](docs/INSTALLATION.md)** -

如果遇到 git 相关报错，可以尝试（注意：这会覆盖你对 WanGP 源码的本地改动）：
```bash
git fetch origin && git reset --hard origin/main
conda activate wan2gp
pip install -r requirements.txt
```
确认一切正常后即可删除旧 conda 环境：
```bash
conda uninstall -n old_wan2gp --all  
```

#### 无头运行（批处理）：

不启动网页界面，处理已保存的队列：
```bash
# 处理保存的队列
python wgp.py --process my_queue.zip
```
在网页界面里创建队列、用「保存队列（Save Queue）」存好，再无头处理。详见 [CLI 文档](docs/CLI.md)。

## 🐳 Docker：

**Debian 系（Ubuntu、Debian 等）：**

```bash
./run-docker-cuda-deb.sh
```

此自动脚本会：

- 自动检测你的 GPU 型号与显存
- 为你的 GPU 选择最优 CUDA 架构
- 需要时安装 NVIDIA Docker runtime
- 构建包含全部依赖的 Docker 镜像
- 以适合你硬件的最优设置运行 WanGP

**Docker 环境包含：**

- NVIDIA CUDA 12.4.1 与 cuDNN 支持
- PyTorch 2.6.0（CUDA 12.4）
- 为你的 GPU 架构编译的 SageAttention
- 性能优化环境变量（TF32、线程等）
- 自动挂载缓存目录，加快后续运行
- 当前目录挂载进容器——下载的模型、LoRA、生成的视频与文件都保存在本地

**支持的 GPU：**RTX 40XX、RTX 30XX、RTX 20XX、GTX 16XX、GTX 10XX、Tesla V100、A100、H100 等。

## 📦 安装

见[引导式安装方式](#-快速开始)，包括 **[WanGP Manager（实验性，Windows）](#wangp-manager实验性windows)** 及其永久下载链接。下面的指南覆盖手动安装与可选组件。

### Nvidia
各代 GPU 的详细安装说明：
- **[安装指南](docs/INSTALLATION.md)** - GTX 10XX、RTX 20XX 到 RTX 50XX 的完整安装说明
- **[可选 DLSS 5 超分器](docs/DLSS5.md)** - 原生分辨率精修、空间超分与帧生成的运行时安装


### AMD
各代 GPU 的详细安装说明：
- **[安装指南](docs/AMD-INSTALLATION.md)** - RDNA 4、3、3.5 与 2 的完整安装说明

## 🎯 使用

### 基础用法
- **[入门指南](docs/GETTING_STARTED.md)** - 第一步与基础用法
- **[模型总览](docs/MODELS.md)** - 可用模型与各自能力
- **[提示词指南](docs/PROMPTS.md)** - WanGP 如何解读提示词、图片作提示词、增强器与宏

### 高级功能
- **[Deepy 助手](docs/DEEPY.md)** - 在 Gradio、CLI 或独立 Web 模式启动 Deepy；配置工具、媒体引用、保存会话与手机访问
- **[鉴权、HTTPS 与反向代理](docs/AUTHENTICATION.md)** - 保护网页访问、用 `--public-url` 配置代理托管、设置 MCP OAuth
- **[远程 LLM](docs/REMOTE_LLMS.md)** - 为 Deepy 与提示词增强器配置 Codex、Claude Code 与 OpenCode 提供商
- **[LoRA 指南](docs/LORAS.md)** - LoRA 的使用与管理
- **[微调模型](docs/FINETUNES.md)** - 手动向 WanGP 添加新模型
- **[VACE ControlNet](docs/VACE.md)** - 高级视频控制与编辑
- **[处理指南](docs/PROCESSING.md)** - 预处理、蒙版、滑动窗口与后处理
- **[命令行参考](docs/CLI.md)** - 全部命令行选项

## 📚 文档

- **[变更日志](docs/CHANGELOG.md)** - 最新更新与版本历史
- **[故障排查](docs/TROUBLESHOOTING.md)** - 常见问题与解决方案

## 📚 视频指南
- 讲解 VACE 用法的优质视频：\
https://www.youtube.com/watch?v=FMo9oN2EAvE
- 另一个 VACE 指南：\
https://www.youtube.com/watch?v=T5jNiEhf9xk

## 🔗 相关项目

### 更多「显存贫民」模型
- **[HuanyuanVideoGP](https://github.com/deepbeepmeep/HunyuanVideoGP)** - 最佳开源文生视频生成器之一
- **[Hunyuan3D-2GP](https://github.com/deepbeepmeep/Hunyuan3D-2GP)** - 图生 3D 与文生 3D 工具
- **[FluxFillGP](https://github.com/deepbeepmeep/FluxFillGP)** - 基于 Flux 的重绘/外扩工具
- **[Cosmos1GP](https://github.com/deepbeepmeep/Cosmos1GP)** - 文生世界与图/视频生世界
- **[OminiControlGP](https://github.com/deepbeepmeep/OminiControlGP)** - Flux 衍生的物体迁移应用
- **[YuE GP](https://github.com/deepbeepmeep/YuEGP)** - 带乐器与人声的歌曲生成器

---

<p align="center">
由 DeepBeepMeep 用 ❤️ 制作 · 中文版界面与中文 README 由 WANGP-CN 维护
</p>
