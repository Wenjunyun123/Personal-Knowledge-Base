---
author: 技术爬爬虾
source: AI整理 - 抖音
url: https://v.douyin.com/r7HC69RdAHs/
saved: 2026-12-08 23:00:20
tags:
  - 笔记同步助手
  - APP
  - AI新星计划
  - 计算机
  - 编程
  - 手机
id: b7605915-3e8d-4b71-8704-55c5a16d4022
---

## 用 AI 从零开发原生手机 App

**作者：**技术爬爬虾

**主题：**借助 Codex 等 AI Agent，分别完成 Android 与 iOS 原生应用的创建、开发、测试、真机验证与分发。

## 一、为什么在 AI 时代优先选择原生开发

过去使用跨平台框架，可以用一套代码覆盖多个操作系统，从而降低开发成本。但在 AI 辅助编程已经成为主流的背景下，编写代码的门槛和成本显著下降，AI 可以分别为 Android 与 iOS 生成原生代码。

与跨平台方案相比，原生应用通常能获得更流畅的交互体验，也能更充分地调用摄像头、传感器、通知、灵动岛等系统能力。因此，如果条件允许，可以直接开发 Android 与 iOS 原生应用。

![[笔记同步助手/images/32215e160132ddf16edcee280353f669_MD5.jpg|视频开篇介绍 AI 开发原生手机应用]]

视频开篇介绍 AI 开发原生手机应用

![[笔记同步助手/images/c52ccf3b0ba70d24ab96ccce9210f26a_MD5.jpg|Android 与 iOS 原生开发及系统能力示意]]

Android 与 iOS 原生开发及系统能力示意

## 二、准备开发环境

### Android 开发环境

-   开发 Android 应用不限定电脑操作系统，可使用 Windows、macOS 或 Linux。视频以 Windows 为例。
-   安装 Git，用于管理代码仓库。
-   安装 AI Agent 工具，示例使用 Codex。
-   下载并安装 Android Studio，安装时勾选 Android Virtual Device，以配置 Android 模拟器组件。
-   在配置向导中选择“标准”，由 Android Studio 自动配置 JDK、Android SDK、模拟器等工具。

![[笔记同步助手/images/2dd556c0efd0d2dc3b9d4f34d7bfa64b_MD5.jpg|Android Studio 安装与 Android Virtual Device 选项]]

Android Studio 安装与 Android Virtual Device 选项

![[笔记同步助手/images/2e0f634ef2f5e6bde8bb0ca11dfee71d_MD5.jpg|Android Studio 标准配置向导]]

Android Studio 标准配置向导

### iOS 开发环境

-   开发 iOS 原生应用需要使用苹果电脑。
-   安装 Git、AI Agent 工具以及 Xcode。
-   在 Xcode 首次启动时选择所需的 iOS 模拟器版本，并为 AI Agent 操作 Xcode 设置相应权限。

![[笔记同步助手/images/af569817724d836fc7ad5248073f2b2a_MD5.jpg|macOS App Store 中下载安装 Xcode]]

macOS App Store 中下载安装 Xcode

## 三、创建 Android 项目

1.  在 Android Studio 中选择 New Project，并使用 Empty Activity 模板。
2.  该模板采用 Jetpack Compose，这是 Google 推荐的现代 Android 原生开发方式。
3.  使用 Kotlin 编写界面，采用声明式 UI 模式，其开发思想与 React、Vue 等现代前端框架相近。
4.  填写项目名称；如有域名，也可以一并填写。
5.  选择应用需要兼容的 Android SDK 版本。仅供个人设备使用时，可以选择与手机系统相近或较高的版本；如果希望覆盖更多设备，则应选择较低的最低兼容版本。
6.  完成项目创建，等待 Gradle 构建并下载依赖。

![[笔记同步助手/images/5821430b4deaf74de07809fe48e3909d_MD5.jpg|Android Studio 的 Empty Activity 项目模板]]

Android Studio 的 Empty Activity 项目模板

![[笔记同步助手/images/e76045a9c26dec139d47b5513475c444_MD5.jpg|Android 项目的名称与最低 SDK 版本设置]]

Android 项目的名称与最低 SDK 版本设置

![[笔记同步助手/images/d64f7e21fee02739a6f5f3944a2219a9_MD5.jpg|Gradle 构建并下载项目依赖]]

Gradle 构建并下载项目依赖

## 四、创建 Android 模拟器并运行项目

1.  在 Android Studio 右侧的 Device Manager 中添加虚拟设备。
2.  选择默认的 medium 尺寸设备，其余配置保持默认，完成模拟器创建。
3.  在顶部工具栏选择刚创建的模拟器，点击 Debug 运行项目。
4.  看到应用在模拟器中显示“Hello, Android”，说明项目已经可以正常运行。

模拟器不仅用于预览应用，也为后续 AI Agent 自动安装、运行和测试应用提供环境。

![[笔记同步助手/images/44e700c3f2011db14668473d7cd30500_MD5.jpg|Device Manager 创建 Android 虚拟设备]]

Device Manager 创建 Android 虚拟设备

![[笔记同步助手/images/7e7d585b69aadd9fc9f853bf20494f9c_MD5.jpg|应用在 Android 模拟器中运行并显示 Hello Android]]

应用在 Android 模拟器中运行并显示 Hello Android

## 五、使用 Codex 通过提问对齐需求

需求不清晰时，直接让 AI 编写代码容易出现偏差。视频建议先开启计划模式，并使用 grilling skill，让 AI 通过连续提问补全需求，再形成实施计划。

1.  在 Codex 中新建聊天并添加 Android Studio 创建的项目文件夹。
2.  开启计划模式，先让 AI 给出开发计划，确保双方理解一致。
3.  如果已有详细需求，可以直接粘贴给 AI；如果只有模糊想法，则通过 grilling skill 把需求整理成一组选择题。
4.  在 Codex 的 skills 目录中安装 grilling skill。视频从相关技能仓库的 `skills/productivity/grilling` 文件夹复制到用户目录下的 `.codex/skills`。
5.  在 Codex 中通过 `@` 调用该 skill，并输入初步想法。
6.  逐项回答 AI 的问题，直至功能、交互和技术约束基本明确，再确认计划并开始实施。

视频中的示例项目是“万能提醒”App，用于在离家时提醒用户完成预设事项。AI 围绕使用平台、提醒方式、提醒时段、离家判断依据、后台运行能力和通知强度等问题展开提问。

![[笔记同步助手/images/99a5872b5fedf88a61e56bdd55bf9244_MD5.jpg|Codex 选择 Android 项目并开启计划模式]]

Codex 选择 Android 项目并开启计划模式

![[笔记同步助手/images/9187371f8d6809f4927d433e606182ec_MD5.jpg|安装 grilling skill 并在 Codex 中调用]]

安装 grilling skill 并在 Codex 中调用

![[笔记同步助手/images/828abb86a3eb47d10308bb1e46484625_MD5.jpg|grilling skill 将模糊需求转换为连续选择题]]

grilling skill 将模糊需求转换为连续选择题

![[笔记同步助手/images/609c21ad01fa90639864f7b70a303808_MD5.jpg|Codex 展示完整实施计划并开始执行]]

Codex 展示完整实施计划并开始执行

## 六、AI 自动开发与模拟器测试

计划确认后，Codex 开始修改代码。开发期间，AI 可以识别本机的 Android 模拟器，自动安装并运行应用、执行测试流程，再根据测试结果继续调整代码。这个环节无需手动反复操作模拟器。

示例应用最终采用以下思路：优先使用家庭 Wi-Fi 作为离家线索，并将手机断开家庭 Wi-Fi 视为离家状态。同时，应用需要在后台持续运行，并采用类似闹钟的强提醒方式，即使手机处于静音状态也能发出提醒。

![[笔记同步助手/images/d5db795bfa7c04a903ad83f9d3d994ee_MD5.jpg|Codex 自动识别模拟器并运行测试]]

Codex 自动识别模拟器并运行测试

## 七、在 Android 真机上安装与测试

1.  在手机“关于本机”页面连续点击版本号七次，开启开发者模式。
2.  进入系统与更新中的“开发者选项”，打开“允许 USB 调试”。
3.  使用数据线连接电脑和手机，USB 连接模式选择“传输文件”。
4.  回到 Codex，告诉 AI 已连接真机并要求测试。
5.  AI 尝试将测试包安装到手机，用户按提示完成安装授权。
6.  进入应用并按照 AI 的指引开启通知等系统权限。
7.  让 AI 验证提醒功能，例如确认是否听到铃声和看到通知。

真机测试通过后，还可以开启提醒开关，确认应用处于后台监测状态，再熄屏模拟离家场景。走到楼下时，应用应触发闹铃提醒，并在亮屏后显示对应事项。

![[笔记同步助手/images/1bd161a9903e398cb93caddff0177b5e_MD5.jpg|Android 手机开启开发者选项与 USB 调试]]

Android 手机开启开发者选项与 USB 调试

![[笔记同步助手/images/6005984f061c9f76a4091d21177550eb_MD5.jpg|Codex 在 Android 真机上安装并测试应用]]

Codex 在 Android 真机上安装并测试应用

![[笔记同步助手/images/e303c2ef649dc21c99bc9ed45a83e96e_MD5.jpg|离家提醒在真机熄屏状态下触发]]

离家提醒在真机熄屏状态下触发

## 八、分发 Android 应用

### 免费分发：GitHub 与 APK

1.  让 Codex 创建 GitHub 仓库，并提交完整源代码。
2.  在仓库的 Releases 中发布 APK 文件。
3.  其他用户可以从 GitHub 仓库下载 APK 并直接安装使用。

![[笔记同步助手/images/437d38e820ec39a7565a73f1eb0d2b9e_MD5.jpg|GitHub 开源仓库及 Releases 中的 APK 文件]]

GitHub 开源仓库及 Releases 中的 APK 文件

### 商店分发：Google Play

1.  进入 Google Play Console，注册个人或组织开发者账号；个人开发者账号需要支付一次注册费。
2.  创建应用，填写名称等基础信息。
3.  在发布概览中补充应用描述、图标等内容。
4.  在 Test and release 中通过邮箱邀请测试者。视频指出，新应用需要至少 12 名测试者参与连续 14 天测试。
5.  让 Codex 创建签名密钥，并将应用打包为带签名的 AAB 文件。
6.  将 AAB 上传到 Google Play Console，等待测试期结束后发布。
7.  妥善保存 JKS 密钥文件，后续版本更新仍需使用同一密钥签名。

![[笔记同步助手/images/eb90ca4ed7354f12e8d3267fb62420e8_MD5.jpg|Google Play Console 创建应用与填写基础信息]]

Google Play Console 创建应用与填写基础信息

![[笔记同步助手/images/80b79e4b27b06c8cdc84a5a521ff39e8_MD5.jpg|Codex 生成签名密钥及 AAB 安装包]]

Codex 生成签名密钥及 AAB 安装包

## 九、创建 iOS 项目

1.  在 Xcode 中选择 New Project，并通过 Choose Template 创建项目。
2.  选择 iOS App 模板，填写产品名称和 Bundle Identifier。Bundle Identifier 应使用全局唯一标识。
3.  开发框架选择 SwiftUI，编程语言选择 Swift；这是 Apple 当前推荐的 iOS 原生开发方式。
4.  本地数据存储推荐使用 SwiftData。
5.  选择项目保存路径并完成配置。
6.  Xcode 右侧会显示预览画布，代码修改可以实时同步到预览界面。

![[笔记同步助手/images/6a9e66ceaa463c267ea86e01f4ae9a0e_MD5.jpg|Xcode 创建 iOS App 项目并选择 SwiftUI]]

Xcode 创建 iOS App 项目并选择 SwiftUI

![[笔记同步助手/images/df80b295c021eca95258c41dd86804d5_MD5.jpg|Xcode 代码编辑区与实时预览画布]]

Xcode 代码编辑区与实时预览画布

## 十、使用 Codex 开发并测试 iOS 应用

1.  在 Codex 中新建项目，添加刚创建的 Xcode 项目文件夹。
2.  沿用前述流程：先进入计划模式，与 AI 对齐需求并确认计划，再开始实施。
3.  开发过程中，AI 自动调用 iOS 模拟器，验证应用功能。
4.  在 Xcode 中登录用于开发的 Apple 账户。
5.  在 iPhone 的“隐私与安全性”中开启开发者模式，并按提示重启手机。
6.  在开发者模式界面选择同一局域网内的 Mac 电脑，输入配对码完成连接。
7.  回到 Codex，告知 AI 已连接真机并要求测试。
8.  按 Codex 指引，在 iPhone 的开发者设置中信任该 Apple 账户，随后由 AI 继续安装和测试。

![[笔记同步助手/images/24d0ebbe36479dd2536c1a8a9acff5a9_MD5.jpg|Codex 调用 iOS 模拟器自动测试应用]]

Codex 调用 iOS 模拟器自动测试应用

![[笔记同步助手/images/986d0b50b04adb4cc3f9b0db71652d83_MD5.jpg|iPhone 开启开发者模式并与 Mac 配对]]

iPhone 开启开发者模式并与 Mac 配对

## 十一、iOS 应用的安装期限与分发方式

### 免费 Apple 开发者账户

如果未开通付费 Apple Developer Program，通过 Xcode 安装到个人 iPhone 的应用通常只有 7 天有效期。到期后，需要在 Mac 上使用 Xcode 重新签名并部署一次。

### 方案一：加入 Apple Developer Program

-   在 Mac 的 App Store 中搜索并安装 Apple Developer App。
-   登录 Apple 账户并注册开发者会员。
-   该服务按年付费。
-   开发的应用安装在个人设备上后，有效期可延长至一年。
-   注册会员后，才可以将应用上传到 App Store，进行分发或销售。

![[笔记同步助手/images/4ccc5bc028052165847361642adc611e_MD5.jpg|Apple Developer App 注册与开发者会员]]

Apple Developer App 注册与开发者会员

### 方案二：使用 AltStore 侧载

1.  将应用打包为 IPA 文件。
2.  使用 AltStore 等侧载工具将 IPA 安装到 iPhone。
3.  侧载方式仍受到 7 天期限限制，但 AltStore 提供自动刷新机制，可在后台为侧载应用续期。
4.  这种方式无需承担会员费用，适合长期使用自己开发的个人应用。

![[笔记同步助手/images/cfbbf4faa8651b2f79c76ac5357fbf5e_MD5.jpg|使用 AltStore 安装 IPA 格式应用]]

使用 AltStore 安装 IPA 格式应用

## 十二、完整工作流总结

1.  安装对应平台的原生开发环境：Android 使用 Android Studio，iOS 使用 Xcode。
2.  创建原生项目，并配置模拟器或真机测试环境。
3.  将项目文件夹添加到 Codex。
4.  先开启计划模式，通过 grilling skill 或详细需求文档对齐需求。
5.  确认计划后，让 AI 编码，并自动调用模拟器测试。
6.  连接真机，处理系统权限与开发者设置，完成真实场景测试。
7.  根据用途选择分发方式：Android 可发布 GitHub APK 或上传 Google Play；iOS 可加入 Apple Developer Program 后发布 App Store，或使用 IPA 配合 AltStore 侧载。

**核心思路：**让 AI 负责重复性的编码、运行和测试工作，同时通过计划模式与结构化提问，确保最终实现符合真实需求。

## 全文整理

开发一款原生手机 App，从未像今天这么简单。我们只需要一台电脑、一部手机和一根数据线，然后借助 AI，就能开发出自己想要的应用。

我建议直接开发原生手机应用。过去我们选择跨平台开发框架，是为了用一套代码兼顾多个平台，从而降低开发成本。但是在 AI 时代，编写代码的门槛和成本已经大幅降低，我们完全可以让 AI 分别为不同平台生成原生代码。原生应用的体验更加丝滑跟手，还能在最大程度上调用手机硬件，发挥系统的原生能力，例如摄像头、传感器、灵动岛系统以及通知等。

本期视频将带来一份手把手的完整教程。我们用几分钟的时间看看如何借助 AI，从零开始在 Android 和 iOS 两大手机操作系统上开发出属于自己的原生 App。

我们先来看如何开发一个 Android App。开发 Android 应用并不挑电脑，我们可以使用 Windows、macOS、Linux 等各种电脑系统。这里以 Windows 电脑为例。

开发之前，我们需要先在电脑上安装好 Git，还要准备一个 AI Agent 工具。在我之前的视频《从零开始用国内网络跑通一切 AI Agent》中，已经对这部分内容做过详细介绍。本期视频主要使用 Codex 进行演示。

我们先来到官网下载 Android App 开发工具 Android Studio，然后一路点击“下一步”完成安装。这里需要注意，安装进行到这一步时，要勾选“Android Virtual Device”，也就是 Android 模拟器组件。

接下来我们进入配置向导。这里选择“标准”，它会自动配置 Android 应用所需的开发环境，例如 JDK、Android SDK 和模拟器等工具。

配置完成后，我们新建项目。点击“New Project”，然后选择“Empty Activity”，也就是 Jetpack Compose。这是现代 Android 原生应用模板，使用 Kotlin 语言编写界面，采用声明式 UI 开发模式，其开发思想类似 React 或 Vue 等现代前端框架。因此，Jetpack Compose 也是 Google 目前最推荐的 Android 应用开发方式。

点击“下一步”，接下来填写项目名称。这里我要做一个万能提醒 App，名称可以随意填写。如果有域名，也可以把域名填写在这里。

接下来选择 Android SDK 版本，也就是这个 App 要兼容哪个 Android 版本。我们可以打开手机的“设置”，在“关于手机”或“版本信息”中查看手机的 Android 版本。我使用的手机是 Android 17，而且这个 App 只有我自己使用，所以这里直接选择最高版本。如果希望 App 被更多人使用，可以选择一个较低的版本，以兼容更多手机。

点击“Finish”，项目就创建好了。第一次创建项目时，右下角会执行 Gradle Build，也就是下载依赖。这里需要耐心等待一段时间，等右下角的进度条结束，依赖版本安装完成。

接下来我们创建一个模拟器，先把项目在模拟器中运行起来，同时为 AI 提供一个调试和测试的运行环境。我们在右侧边栏找到“Device Manager”，然后点击加号，点击“Create Virtual Device”，选择默认的 Medium 尺寸，再点击“Next”。所有配置都可以保持默认，最后点击“Finish”，模拟器就创建完成了。

然后在顶部选中刚才创建的模拟器，直接点击 Debug 按钮。运行后，屏幕上打印出“Hello, Android”，说明项目已经在模拟器中成功运行。到这一步，所有的准备工作就完成了。

接下来，我们可以让 AI 帮我们开发这个 App。这里以 Codex 为例，任何 AI Agent 的开发步骤都是一样的。

我们打开 Codex，点击“新聊天”，然后在选择项目的位置点击“新建项目”，在电脑上添加文件夹。选择我们刚才在 Android Studio 中创建项目时使用的文件夹，然后点击“创建项目”。

在动手开发之前，记得先打开“计划模式”，先让 AI 制定一份计划，确保你与 AI 对齐需求。如果你已经有非常详细的需求设计，当然可以直接把需求贴在这里，让 AI 帮你开发。

当然，在大多数场景下，我们可能只有一个模糊的想法，很多功能的实现和具体落地都需要 AI 协助完善。在这种情况下，推荐使用一个名为 Grilling 的 Skill。它会让 AI 不停地向你提问，从而逐步对齐需求。

这个 Skill 可以在 Matt Pocock 的 Skills 仓库中找到。我们来到项目 GitHub 主页，在 Code 区域点击“Download ZIP”，把项目源代码下载下来。进入压缩包后，找到 `skills/productivity` 目录，再找到 `grilling` 文件夹。我们把这个文件夹复制到 C 盘的“用户”目录下，进入你的用户名文件夹，打开 `codex/skills`，将 `grilling` 文件夹复制到这里。

然后回到 Codex，开启“计划模式”，输入 `@` 调用这个 Grilling Skill，并把你的初步想法贴上去。这里我想做一个提醒类 Skill：当用户离家时，提醒用户处理预设事项，例如带饭等。

接下来，Codex 给出了几个选项让我们选择，这样就把一份完整的需求设计变成了选择题。例如，它会问第一版准备怎么使用，这里我选择“自己使用”；然后询问第一版是否先只做 Android 版本，这里我选择“只做 Android”；接着询问提醒方式，这里我选择第二个选项，也就是刚离开家时也可以提醒。

Codex 还会询问 App 的提醒时段，这里我选择每天的指定时段。随后，它又问了三个问题，这三个问题也是 App 技术实现的核心。可以看到，它准备使用家庭 Wi-Fi，并通过断开手机与家庭 Wi-Fi 的连接，将其作为优先验证的离家线索，这一设计非常合理。

虽然我的需求中根本没有说明具体的技术实现方式，但在 AI 的反复提问中，它大致判断出了我的需求，并设计出了比较合适的技术方案。

我再把剩下的问题回答一下。第九个问题也非常关键：它询问我能否接受 App 在后台持续运行。这里我选择“可以接受”，并回答了其他三个问题。

第十四个问题是提醒方式。我希望提醒力度更强一些，即使手机处于静音状态也可以提醒，所以选择了第三个选项，也就是像闹钟一样提醒。这里又问了三个问题，我也逐一进行了回答。

Codex 总共问了我们十五个问题，把整个 App 各方面的功能都沟通清楚。确认使用这个 Grilling Skill 后，就把软件设计中的开放性问题变成了选择题，非常方便。

现在计划已经编写好了，我们可以点击查看 AI 制订的计划。如果有需要修改的地方，可以直接告诉它，并让它进行修改。总体上我对这份计划比较满意，于是点击“实施此计划”。

AI 编程时，可以自动识别电脑上的 Android 模拟器，在模拟器中运行 App 并进行测试，整个过程完全不需要手动操作，非常省心。所有测试流程都可以自动完成，过了一会儿，App 就开发完成了。

接下来，我们在真机上进行测试。打开手机“设置”，找到“关于手机”或“版本信息”，连续点击版本号七次，提示已经处于开发者模式，这样就开启了手机的开发者模式。然后进入“系统与更新”或“开发者选项”，打开“允许 USB 调试”开关。

接下来找一根数据线，把电脑和手机连接到一起。USB 连接模式可以选择“传输文件”。然后回到电脑上的 Codex，告诉它已经连接了真机，请它帮忙测试。

接下来我们配合 Codex 进行测试。它首先尝试把测试包安装到手机上。此时在手机上授权，允许它把 App 安装进去。随后，它提醒我进入 App，并根据 App 内的指引打开各项系统权限。我按照它的指引打开系统权限，它便继续进行测试。

过了一会儿，它询问我有没有听到铃声通知。确实听到了铃声，于是我选择“听到了”。这样，Codex 在真机上的测试也完成了。

接下来，我出门后再用真机实测一下。先打开提醒开关，界面显示“监测中”，表示 App 正在后台运行。随后让手机熄屏，模拟正常出门的状态。走到楼下时，我听到了闹铃提醒；点亮手机后，也可以看到当前的提醒事项。至此，整个 App 就开发完成了。

App 开发好后，我们再来看如何分发给别人使用。这里有两种分发方式：一种是开源分发，也就是免费提供给别人使用；另一种是上传到 Google Play 等分发渠道，提供付费下载。我们先看如何进行免费分发。

在 Codex 中输入指令，让它把项目提交到 GitHub，作为开源仓库。Codex 随后把项目上传到了 GitHub。点击进入仓库，可以看到其中包含这个 App 的所有源代码。在 Releases 中，它已经发布了 APK 文件，其他人可以直接在仓库中下载 GitHub 上的 APK 并使用。

接下来，我们看如何把 App 上传到 Google Play。首先进入 Google Play 控制台，选择账号类型。如果是个人账号，就选择“您自己”，然后点击“开始第一次注册开发者账号”。注册开发者账号需要支付一次性注册费，之后一路填写完表单即可。

注册完成后回到首页，点击“Create App”，然后填写 App 的基础信息。

回到首页后，在“Publish overview”中继续填写一些信息，包括 APP 的描述、Logo 等。

下一步是需要重点完成的环节：在“Test and release”中通过添加邮箱的方式，至少邀请 12 名测试者参与测试。根据 Google Play 的要求，至少需要 12 名测试者连续测试 14 天，应用才能上线。

最重要的一步是上传 AAB 格式的安装包。我们打开 Codex，告诉它：“帮我创建一个签名，并将 APP 打包成带签名的 AAB 安装包。”Codex 随后完成了签名和打包。我们只需将生成的 AAB 格式安装包上传到 Google Play 控制台即可。

同时，要妥善保存 JKS 格式的密钥文件。后续更新 APP 版本时，也必须使用这个密钥文件进行签名。

等待 14 天测试周期结束后，我们的 APP 就可以正式上线 Google Play。

接下来，我们开始开发 iOS 原生 APP。iOS 应用只能使用苹果电脑开发。开发之前，需要在 Mac 上安装好 Git，以及一款 AI Agent 工具。这里仍然以 Codex 为例。

打开 Mac 的 App Store，搜索 Xcode。Xcode 是苹果官方提供的 iOS 软件开发工具，将其下载并安装。安装过程中需要选择需要的模拟器。由于我们要开发 iOS 应用，因此选择安装 iOS 27.2。

接下来需要设置 AI Agent 操作 Xcode 时的权限。由于主要使用 AI 进行开发，这里选择“Always”。等待 iOS 模拟器安装完成后，点击“Continue”，再点击“New Project”，然后选择“Choose Template”，从模板创建项目。

模板选择“iOS App”，接着填写产品名称和公司的标识符。这里的 Bundle Identifier 应当使用全网唯一的标识。随后选择 SwiftUI 作为开发框架和编程语言。SwiftUI 也是苹果目前推荐的开发框架。

在数据存储方式方面，推荐使用 Swift Data。点击“Next”，选择项目的本地保存路径，项目配置就完成了。

配置完成后，可以看到右侧自动打开预览画布。左侧对代码的修改会实时同步到右侧预览画布中。

接下来正式进入代码开发环节。打开 Codex，点击选择项目或添加新项目，在文件夹选项中点击“Add”，找到刚才创建的项目文件夹并选中。

继续沿用之前的需求，先让 AI 输出一份开发计划。确认计划无误后，点击“Start Implementation”，开始实施。AI 在开发过程中会自动调用这台电脑上的 iOS 模拟器，对 APP 的功能进行验证。

过一段时间，APP 就开发完成了。

接下来，让 Codex 连接真机进行验证。第一步是在 Xcode 中登录自己的 Apple 账户：点击右上角的小云朵按钮，再点击“Sign In”，登录自己的 Apple 账户。

随后在 iPhone 上点击“设置”，进入“隐私与安全性”，找到“开发者模式”并将其开启。重启 iPhone 后，重新进入开发者模式界面，可以看到与手机处于同一局域网内的 Mac 电脑。

这里选择自己的 Mac，然后在 Mac 上输入手机上显示的配对码，即可完成手机与 Mac 的配对。

回到 Codex，告诉它：“我已连接真机，请再帮我测试一下。”Codex 要求进入手机“设置”中的“开发者 App”界面，并信任这个 Apple 账户。按照提示操作，在手机上信任该 Apple 账户后，Codex 会继续开发，并在真机上完成测试。

至此，我们开发的 iOS APP 已经可以直接在手机上使用。

不过，这存在一个限制：如果没有开通苹果付费开发者账户，通过 Xcode 安装的 APP 只有 7 天有效期。7 天后，需要在电脑上使用 Xcode 重新签名并重新部署一次。

解决这一问题有两种方案。

第一种方案是开通苹果开发者会员。在 Mac 的 App Store Connect 中搜索并下载“Apple Developer”应用，点击左下角登录 Apple 账户，即可在该应用内注册并加入苹果开发者计划。不过，这一身份每年都需要缴纳费用。

注册为苹果开发者会员后，使用 Xcode 开发并安装到自己手机上的软件，有效期将变为 1 年。而且，只有注册为会员，才能将开发的 APP 上传到 App Store，进行分发或销售。

另一种使用自己开发的 APP 的方法，是采用侧载安装。侧载是指不通过官方 App Store，而是借助其他方式安装应用。

我们可以使用侧载安装工具，例如 AltStore。首先将自己的 APP 打包成 IPA 格式的安装包，然后使用 AltStore 将 APP 侧载到手机上。

虽然这种方式仍然受到 7 天使用期限的限制，但 AltStore 提供了自动刷新机制，会在后台自动刷新侧载应用，为这些应用续期。采用这种方式无须承担苹果开发者会员费用，也可以长期使用自己开发的 APP。

视频时长 13分44秒 · 计费 15 积分 · 积分余额 758

AI整理设置可以[点此调整](https://my.bijitongbu.site/settings)

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/71c3691b-01c7-4422-852d-f79187e786d5?u=https%3A%2F%2Fv.douyin.com%2Fr7HC69RdAHs%2F&s=vtoa)