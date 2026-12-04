# Gate of Babylon

Unity URP (2022.3) 个人渲染技术研究与 TA 工具库工程。

- **Unity 版本**：`2022.3.62f3c1`
- **渲染管线**：Universal Render Pipeline (URP 14，源码内嵌于 `Babylon/Packages/` 含自定义扩展)
- **AI / MCP 桥接**：内嵌 [AnkleBreaker Unity MCP](Babylon/Packages/com.anklebreaker.unity-mcp/README.md) `v2.41.5`（配套 `.cursor/mcp.json` / `.codex/config.toml`）

> 早期附带的 Roguelike 游戏 Demo（`Assets/1Game/`）、策划文档（`docs/`）、`笔记` 与 `skill` 目录已从本仓库移除或迁移至独立仓库，需要时可在 git 历史中追溯。

---

## 目录结构

```
Gate-of-Babylon/
├── Babylon/                                        # Unity 主工程
│   ├── Assets/
│   │   ├── ArtRes/                                 # 基础测试网格、Lookdev 校准资产与角色模型
│   │   ├── Effect/                                 # 渲染效果实验
│   │   │   ├── PBRToon/                            # 卡通渲染（Base / Face / Hair + Atlas 阴影）
│   │   │   ├── Cloud/                              # 云与局部体积雾（HorizonVolumeFog / SkyCloudsURP）
│   │   │   ├── Water22Neilyodog/                   # NPR 水体（TLWater / NPRWater）与 PBR 水体
│   │   │   ├── VFXWaterMa/                         # 特效水体（双层法线 / SSS / Matcap）
│   │   │   ├── GlitchImageBlock/                   # 故障扰动特效 Shader
│   │   │   └── BakeSingleObjLightmap/              # 单物体 Lightmap 烘焙实验场景
│   │   ├── PostProcess/                            # 后处理 RenderFeature（NPRDiffusion / ToonOutline）
│   │   ├── Shader/                                 # 通用 Shader（Lit_BentNormal / BaseVFX / Checkerboard）
│   │   ├── Tools/                                  # 美术 / TA / 优化 Editor 工具集
│   │   ├── RenderSetting/                          # URP 管线资产、RendererData、VolumeProfile
│   │   ├── Scene/                                  # 展示与 Lookdev 场景
│   │   └── Package/                                # 第三方插件（Amplify Shader Editor）
│   └── Packages/
│       ├── com.unity.render-pipelines.universal/   # 内嵌 URP 源码（Bloom & Tonemapping 扩展）
│       ├── com.unity.render-pipelines.core/        # 内嵌 SRP Core 源码
│       ├── com.anklebreaker.unity-mcp/             # Unity MCP 编辑器桥接插件（v2.41.5）
│       └── moe.meryuhi.effects.fog/                # URP Fog Effects
└── 嗯之宝库/                                        # 离线资产包与 DCC / 截帧工具
    ├── package/                                    # GPU 蒙皮 / 云 / 视差云 .unitypackage 归档
    └── Tools/                                      # 3ds Max / Photoshop / RenderDoc 辅助工具
```

---

## 场景一览

| 场景 | 路径 | 用途 |
|------|------|------|
| **Lookdev** | `Babylon/Assets/Scene/Lookdev/Lookdev.unity` | 标准灰球 / 铬球 / 色卡 Lookdev 与体积云代理测试 |
| **ShowScene** | `Babylon/Assets/Scene/ShowScene/ShowScene.unity` | 水体、故障扰动等效果综合展示 |
| **RoleShow** | `Babylon/Assets/Scene/ShowScene/RoleShow.unity` | 角色卡通渲染（PBRToon + Atlas 阴影）展示 |
| **BakeSingleLightMap** | `Babylon/Assets/Effect/BakeSingleObjLightmap/BakeSingleLightMap.unity` | 单物体光照贴图烘焙测试 |
| **SkyCloudsDemo** | `Babylon/Assets/Effect/Cloud/SkyCloudsURP/Examples/SkyCloudsDemo.unity` | SkyCloudsURP 云效果示例场景 |

---

## 🎨 渲染模块

### 1. URP 后处理源码扩展

直接基于 `Babylon/Packages/com.unity.render-pipelines.universal/` 进行源码级扩展：

| 模块 | 说明 |
|------|------|
| **Bloom 扩展** | 在 URP 默认模式外增加轻量 Kawase **nBloom**，以及移植自 DanbaidongRP / CasualBloom 的 **PC 分层高斯**模式 |
| **Tonemapping 扩展** | 新增 **GT** / **ACESSimple** / **UE4** 等色调映射算法 |

- 详细文档：[PostProcess_README.md](Babylon/Packages/com.unity.render-pipelines.universal/PostProcess_README.md)

### 2. RenderFeature 后处理（`Assets/PostProcess/`）

| 模块 | 说明 |
|------|------|
| **NPRDiffusion** | NPR 扩散光晕后处理（亮度阈值提取 + Kawase 模糊） |
| **ToonOutline** | 基于背面法线外扩的卡通描边 RenderFeature，配合 `PBRToon` 使用 |

> 注：`NeilyodogBloom/` 为早期 RenderFeature 备份（已合入内嵌 URP Bloom 源码，目录已废弃）。

### 3. 角色与风格化效果（`Assets/Effect/`）

| 模块 | 说明 | 文档 |
|------|------|------|
| **PBRToon** | Base / Face / Hair 三套卡通渲染 Shader，支持角色 Shadow Atlas、PCF/PCSS 阴影滤波、Shadow Ramp 与描边 | [PBRToonReadme.md](Babylon/Assets/Effect/PBRToon/PBRToonReadme.md) |
| **HorizonVolumeFog** | URP 14 局部 Ray March 体积云 / 体积雾（含程序化 3D 噪声与网格 SDF 烘焙、`ModelToFogWindow` 转换工具） | [README.md](Babylon/Assets/Effect/Cloud/HorizonVolumeFog/README.md) |
| **SkyCloudsURP** | 风格化云与 Raymarch 云实验 | — |
| **Water22Neilyodog** | `NPRLike`（NPRWater / TLWater，含 SDF 岸边泡沫烘焙与 GUI）与 `PBRLike`（WaterPBR） | — |
| **VFXWaterMa** | 特效水体 Shader，支持双层法线混合、SSS 与 Matcap 反射 | — |
| **GlitchImageBlock** | 屏幕/图像块故障扰动特效 | — |

### 4. 通用 Shader（`Assets/Shader/`）

| Shader | 说明 |
|--------|------|
| **Lit_BentNormal** | 基于 URP Lit 的 Bent Normal 扩展 Shader（数据编码在 Mesh UV2），含自定义 ShaderGUI |
| **BaseVFX** | 通用粒子 / 特效 Uber Shader（`BaseVFXGUI`） |
| **Checkerboard** | 棋盘格辅助测试 Shader |

---

## 🛠️ 工具集

### Unity Editor 工具（`Babylon/Assets/Tools/`）

通过 Unity 菜单栏 **`nTools/`** 与 **`Tools_3D/`** 访问，涵盖：

- **美术工具**：批量重命名、贴图规范化、SDF 生成、Outline 平滑法线烘焙、Bent Normal 烘焙、Ramp 生成工具、Prefab 资源快速复制、Lightmap 烘焙套件 / 转换工具
- **TA 工具**：节点式 RGBA 通道重映射、SRP Batcher 兼容性检查、Shader 功能使用检测、Shader 批量替换、材质参数批量调参、文件夹注释工具、贴图调试 Shader
- **性能优化**：场景优化检查（特效 / 材质贴图 / 模型面数）

- 详细文档：[ToolsReadme.md](Babylon/Assets/Tools/ToolsReadme.md)

### 外部 DCC / 截帧工具（`嗯之宝库/Tools/`）

| 目录 | 内容 |
|------|------|
| **3DmaxTools** | `MaxTool_OutlineNormals`（平滑法线导出插件）、Max 动画与模型批量导出、拓扑插件备份 |
| **PSTools** | `TL_UI_SDF_Baker.jsx`（UI SDF 烘焙脚本）与描边工具 |
| **bat&exe / rdcAddon** | RenderDoc CSV 转 FBX 工具与插件修复（[Tools.md](嗯之宝库/Tools.md)） |

---

## 📝 渲染笔记

### 中性灰：UE 填 0.18，Unity 填 0.5（颜色空间差异）

同一个灰球，UE 的 BaseColor 填 `0.18` 就是正确中灰，而 Unity 的 albedo 要填 `~0.5`。原因是**输入框的颜色空间约定不同**（两边最终都在线性空间做光照，区别只在于你填的数字被当成哪个空间的值）：

| 引擎 | 输入框数值被解释为 | 填中灰要填 |
|------|-----------------|-----------|
| **UE**（材质常量 / Constant） | 线性 linear | **0.18** |
| **Unity**（材质 Color 拾色器） | sRGB / gamma | **~0.5** |

- `0.18` 是物理正确的 18% 中灰反照率，本身就是**线性值**；UE 材质常量是线性输入，所以直接填 0.18。
- Unity 的 Color 字段默认是 **sRGB**，填的值会在渲染时解码回线性：`0.5` sRGB → 线性 `≈ 0.214`，与 0.18 接近，肉眼一致。
- 若想在 Unity 得到**精确的 0.18 线性**，应填其 sRGB 编码值 `≈ 0.46`（`0.5` 只是常用近似）。

**换算**：sRGB → 线性 `((c+0.055)/1.055)^2.4`；线性 → sRGB `1.055*c^(1/2.4)-0.055`。

> 前提：Unity 工程为 **Linear** 颜色空间（Project Settings → Player → Color Space）。Gamma 空间不做此解码，行为不同。
