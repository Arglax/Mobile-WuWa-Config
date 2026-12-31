<div align="center">
  <img src="https://img.shields.io/badge/Updated-JAN_1,_2027-blue?style=plastic&logo=github&logoColor=white" />
  <img src="https://img.shields.io/badge/🎯_Target_Version-4.0-green?style=plastic" />
  <img src="https://img.shields.io/badge/Support-Vulkan_&_OpenGL-orange?style=plastic&logo=cog&logoColor=white" />
</div>

<h1 align="center">Mobile WuWa-Config: Mobile Configuration for Wuthering Waves</h1>

<div align="center">

[![Stars](https://img.shields.io/github/stars/Arglax/WuWa-Config?style=social)](https://github.com/Arglax/WuWa-Config/stargazers) &nbsp;&nbsp;&nbsp;<a href="https://github.com/Arglax/WuWa-Config/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-CustomizedMIT-lightgrey?style=plastic" height="30"></a>&nbsp;&nbsp;&nbsp;<a href="https://discord.gg/renjxYBEZM"><img src="https://img.shields.io/badge/Discord-7289DA?logo=discord&logoColor=white&style=plastic" height="30"></a>

</div>

**Mobile WuWa Config** is a set of free Android configs for **Wuthering Waves (WuWa) Version 4.0**. They help you get better graphics, more stable gameplay or higher FPS on Snapdragon and MediaTek phones. There are numerous guides below to help you get started. For further help, join the <a href="https://discord.gg/renjxYBEZM"><img src="https://img.shields.io/badge/Discord-7289DA?logo=discord&logoColor=white&style=plastic" height="40"></a>

---

# 📢 Announcements — DEC 31, 2026
1. **4.0.0b is out: all Stable, Performance and High-Visual configs were rebuilt for Version 4.0.** See [what's new](#-whats-new-in-400b).
2. **New here?** Use the [Mobile Config Patcher (Latest)](https://github.com/Arglax/WuWa-Mobile-Config-Patcher/releases/latest). It's an Android app that applies the configs for you, so you don't have to do it the manual (hard) way.

### 📐 Run the game at a lower resolution

The app also has a **Game Resizer**. It makes the game run at a lower resolution, which gives you more FPS and less heating. Only the game changes, not the rest of your phone.

| Scale | What to expect |
| :--- | :--- |
| **`1.0`** | Default scale. This is how the game normally looks (shown as **Off** in the app) |
| **`0.9`** | Still looks sharp, with a small FPS boost |
| **`0.8`** | Slightly softer picture, better FPS |
| **`0.6 - 0.75`** | Best balance of looks and FPS. Can look a little blurry or jagged |
| **`0.3`** | The lowest the Config Patcher supports. Very blurry, and it may or may not give you better FPS |

With a lower scale, even a low-end phone ***may*** run the heavier configs. Restart the game after changing the scale.

> The Game Resizer needs **Android 13 or newer**, plus Shizuku, AXManager or root. Not sure what those are? Follow the [Shizuku setup guide](https://arglax.github.io/WuWa-Mobile-Config-Patcher/pages/setup-shizuku.html).

---

> [!NOTE]
> ***If KuroGames requests to take down this tool, it will be taken down.***  
> 🔔 Keep an eye on the [forbidden CVars list](#forbidden-cvars-list) at the bottom of this file
 
--- 

## 📖 Table of Contents

- [What's New in 4.0.0b](#-whats-new-in-400b)
- [Which Config Should I Use?](#-which-config-should-i-use)
- [What's Inside](#-whats-inside)
- [Tools & Utilities](#-tools--utilities)
- [Device Compatibility](#-device-compatibility)
- [How to Install](#️-how-to-install-beginner-friendly)
- [File Location](#-file-location)
- [Frequently Asked Questions (FAQ)](#-frequently-asked-questions-faq)
- [Need Help?](#-need-help)
- [Video Tutorials](#-video-tutorials)
- [Credits](#-credits)
- [Forbidden CVars List](#forbidden-cvars-list)
- [Disclaimer](#disclaimer)

---

## 🆕 What's New in 4.0.0b

- **Stable B is new:** sharper rocks, leaves and textures, with reflections on.
- **Stable A** builds on B and keeps trees, plants and land detailed farther away.
- **High-Visual** builds on A with the strongest detail settings, a longer loading range, and better reflections, light and skin.
- **Stable C** is a lighter version of the new Stable B.
- **Performance 1 and Potato** have no grass and no shadows, for more FPS. **Performance 2** stays the heavier one.

> [!WARNING]
> **Performance 1 may ask you to download the SD pack** if you have HD installed. To keep HD, delete its `DeviceProfiles.ini` and remove the `dp.Override` line in `Engine.ini`.

> [!TIP]
> **Want the world to load farther away?** Game version 4.0 cut the loading range. High-Visual raises it with `wp.Runtime.PlannedLoadingRangeScaleExtra=3`. It cost about 12 FPS at Medium resolution on a Poco X6 Pro. If the game stutters in new areas, lower it to `1.5` or delete that line in `Engine.ini`. You can add the same line to other configs under `[SystemSettings]` if your phone has enough RAM. Thanks to Will.Of.D and Brandy for sharing it.

<details>
<summary><b>Click to see the longer loading range</b></summary>
<br>

| Loading range as the game sets it | High-Visual with the longer range |
|---|---|
| <img src=".github/images/4.0.0b/range-before.jpg" alt="Bare far hills"> | <img src=".github/images/4.0.0b/range-after.jpg" alt="Grass on the far hills"> |

</details>

<details>
<summary><b>Click to see how each config looks</b></summary>
<br>

| High-Visual | Stable A |
|---|---|
| <img src=".github/images/4.0.0b/high-visual.jpg" alt="High-Visual"> | <img src=".github/images/4.0.0b/stable-a.jpg" alt="Stable A"> |
| **Stable B** | **Stable C** |
| <img src=".github/images/4.0.0b/stable-b.jpg" alt="Stable B"> | <img src=".github/images/4.0.0b/stable-c.jpg" alt="Stable C"> |
| **Performance 2** | **Performance 1** |
| <img src=".github/images/4.0.0b/performance-2.jpg" alt="Performance 2"> | <img src=".github/images/4.0.0b/performance-1.jpg" alt="Performance 1"> |
| **Potato** | |
| <img src=".github/images/4.0.0b/potato.jpg" alt="Potato"> | |

Same spot and same in-game time on a Poco X6 Pro. High-Visual, Stable A and Stable B are at Ultra High resolution. Stable C, both Performance configs and Potato were photographed with their `Engine.ini` only, where the game does not go above Medium.

</details>

---

## 🧭 Which Config Should I Use?

Pick the one that matches your phone. Not sure? Check the [Config Selector Guide](%5BV4.x%5D%20Working%20Configs/README.md), which lists example phones.

| Config | Best for |
|---|---|
| [Stable A](%5BV4.x%5D%20Working%20Configs/Stable%20Configs/A%20High-End) | High-end phones (Snapdragon 8 Gen 3, Dimensity 9000 and up) |
| [Stable B](%5BV4.x%5D%20Working%20Configs/Stable%20Configs/B%20Mid-End) | Mid-range phones, such as the Poco X6 Pro |
| [Stable C](%5BV4.x%5D%20Working%20Configs/Stable%20Configs/C%20Low-End) | Low-end phones |
| [Performance Configs](%5BV4.x%5D%20Working%20Configs/Performance%20Configs) | More FPS, with simpler graphics |
| [Potato Config](%5BV4.x%5D%20Working%20Configs/Performance%20Configs/Potato%20Config) | Phones that struggle to run the game |
| [High-Visual Config](%5BV4.x%5D%20Working%20Configs/High-Visual%20Config) | Best graphics, for flagship phones |
| [Community Configs](Community%20Configs) | Configs made by other players |

If the game gets too hot or crashes, go one step lower.

---

## 📁 What's Inside

| File | Purpose |
|---|---|
| `Engine.ini` | General fine-tuning for default or preset scalability groups. |
| `DeviceProfiles.ini` | Device-specific overrides — targets GPU-level settings per hardware profile |

> In WuWa, `sg.*` are set in the DeviceProfiles.ini, which are then fine tuned by the cvars in Engine.ini.
**However**, cvars placed under a specific DeviceProfile name will take authority and will be the final value.  

---

## 🧰 Tools & Utilities

<details open>
<summary><b>Click to expand/collapse official suite & tools</b></summary>
<br>

All companion applications, patching tools, and web services are grouped here for easier navigation and utilization:

| Tool | Type | Description | Link |
|---|---|---|---|
| **WuWa Config Patcher** | Android App | Automated config patcher tool with built-in log decryption. | [Download Release](https://github.com/Arglax/WuWa-Mobile-Config-Patcher/releases) \| [Patcher Docs](https://arglax.github.io/WuWa-Mobile-Config-Patcher/) |
| **WuWaLab** | Open Source | Open-source companion app for Wuthering Waves. | [Get Latest Release](https://github.com/Arglax/WuWaLab/releases) |
| **WuWa Custom Metadata Editor** | Auxiliary Utility | Android metadata editor for config distributors. Works solely for WuWa Config Patcher. | [Get Latest Release](https://github.com/Arglax/Custom-Metadata-Builder/releases) |
| **WuWa Portal Web Suite** | Web Application | Includes the Config Selector Engine, Online Log Decryptor, and DeviceProfiles.ini Generator. | [Launch WuWa Portal](https://arglax.github.io/Mobile-WuWa-Config/index.html) \| [Online Log Decryptor](https://arglax.github.io/Mobile-WuWa-Config/tools/log-decryptor.html) |

</details>

---

## 📱 Device Compatibility

These configs are tested mainly on MD8300 chipset, with community inputs to continuously optimize the file. Results may vary per device, especially for those with less than 8GB of Physical RAM.

If a config doesn't work well for your device, many other creators and communities now develop WuWa mobile configs — feel free to experiment, or create and tune your own. 😄

---

## 🛠️ How to Install (Beginner Friendly)
-> In case you're not using the [Config Patcher](https://github.com/Arglax/WuWa-Mobile-Config-Patcher/releases), this is the manual mode.

<details>
<summary>Click to expand step-by-step instructions</summary>

You can also follow along with the video tutorial: https://youtu.be/bB6C8hp_dFQ

### ✅ Requirements

- A **Windows PC or laptop**
- A **USB cable** that fits your phone (USB Type-C, or Micro-USB on older phones)
- Your **Android device**

### 🔧 Step-by-Step

1. **Connect** your Android device to your PC via USB.
2. On your phone, select **"File Transfer" (MTP)** mode.
3. Open **File Explorer** on your PC.
4. Navigate to the config folder on your device (see path below).
5. Paste the provided `Engine.ini` and `DeviceProfiles.ini` into that folder.
6. **Overwrite existing files** if prompted.
7. **Launch Wuthering Waves** and enjoy! 🚀

</details>

---

## 📂 File Location

Navigate to this folder on your Android device:

```text
Internal Storage/
└── Android/
    └── data/
        └── com.kurogame.wutheringwaves.global/
            └── files/
                └── UE4Game/
                    └── Client/
                        └── Client/
                            └── Saved/
                                └── Config/
                                    └── Android/
```

The full path will look something like this (example using Poco X6 Pro 5G):

`This PC\POCO X6 Pro 5G\Internal shared storage\Android\data\com.kurogame.wutheringwaves.global\files\UE4Game\Client\Client\Saved\Config\Android`  
but if on Android,
`...\Android\data\com.kurogame.wutheringwaves.global\files\UE4Game\Client\Client\Saved\Config\Android`
  
---

## ❓ Frequently Asked Questions (FAQ)

<details>
<summary><b>Q: I am having issues with my <code>Client.log</code> or need to analyze crash logs?</b></summary>
<br>

If you encounter log errors or need to inspect game logs, you can easily decrypt them using either option:
* **Web:** Use the online [WuWa Portal Log Decryptor](https://arglax.github.io/Mobile-WuWa-Config/tools/log-decryptor.html) — upload your log and download the decrypted file directly.
* **App:** Use the **Mobile Config Patcher**, which features a built-in internal log decryptor.

</details>

<details>
<summary><b>Q: How do I fix black screen flickering?</b></summary>
<br>

Black screen flickering is usually caused by conflicting or incompatible hardware profiles. You can resolve this by:
1. Generating a fresh profile using the **`DeviceProfiles.ini` Generator** available on the [WuWa Portal](https://arglax.github.io/Mobile-WuWa-Config/index.html).
2. Or simply **deleting your current `DeviceProfiles.ini` file** in your game config folder and letting the game regenerate the default file.

</details>

---

## 📬 Need Help?

Join the **Discord** community for support, updates, and discussions:  
👉 https://discord.gg/renjxYBEZM

---

## 🎬 Video Tutorials

<details>
<summary>Click to expand tutorial links</summary>

**Configuration & Setup**
1. [Config Tutorial Playlist](https://youtube.com/playlist?list=PLn_0LF2KcH65tQ-RoqrgS25wqxV8ZTbfG)
2. [Applying Configs via PC](https://youtu.be/bB6C8hp_dFQ)
3. [Force Recompiling Shaders](https://youtu.be/uxio8GI85PY)

**DeviceProfile & GPU Configuration**
1. [Updating or Creating a DeviceProfile](https://youtu.be/gtmyFKGyl1M)
2. [Creating a Custom DeviceProfile](https://youtu.be/RnHye7emks8)
3. [Sample: Applying a Custom DeviceProfile](https://youtube.com/shorts/49OGYJ3ERWs)
4. [Finding Your DeviceProfile / GPU Family Name](https://youtube.com/shorts/ygf6GUBkx18)
> 💡 Tutorials **#1 and #4** above will help you update the DeviceProfile on your own, without waiting for a config creator to push an update.

**Mobile Config Patcher**
1. [Mobile Config Patcher v1.9.0 Full App Tutorial](https://youtu.be/-__77wGs5hU)

</details>

---

**Useful references for tweaking your own configs:**
- [Epic Games Unreal Engine Console Variables Reference](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-console-variables-reference)
- [FRAMED UE4 Configuration Commands Guide](https://framedsc.com/GeneralGuides/ue4_commands.htm)

---

## 📝 Credits

Maintained by **Arglax**

Big thanks to everyone who contributed through testing, feedback, and sharing knowledge — directly and indirectly:

1. Kuya Thirdy
2. Brandy/yuukinyan (AlteriaX)
3. em00se
4. Eggsee
5. RGCloud
6. Will.Of.D
7. toldyou_idk
8. KRG6187
9. SuiX
10. k4irzw67
11. RabbyDevs
12. nagasemana5608
---

## Forbidden CVars List

> V3.6 Latest Forbidden CVars credits to Brandy's Server  
> https://github.com/Arglax/Mobile-WuWa-Config/blob/main/.github/forbidden_cvars.txt
---

## Disclaimer

> These configurations are provided "as is", without warranty of any kind. While config users have been around for a long time, still:
> *Use at your own risk.*
>
> Support may be offered for the original deployed configs. Any assistance provided is advisory only.
> Any remodification, tuning, or alteration voids author responsibility. I am not liable for crashes, performance issues, data loss, or any other consequences resulting from modified configurations.
>
> Donations are voluntary and do not constitute a purchase, service, or entitlement to support.

---

<a href="https://www.buymeacoffee.com/arglaxaqwv" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/arial-violet.png" alt="Optional Support Me" style="height: 60px !important; width: 217px !important;"></a>

> Support is voluntary and does not affect config availability or updates. I will always do what I can to keep up with Kuro's patches.

---

<details>
<summary>🔎 Tags (for search/SEO purposes)</summary>

Wuthering Waves (WuWa) mobile configs for Android: `Engine.ini` and `DeviceProfiles.ini` files for better FPS, less lag and heating, or higher graphics on Snapdragon and MediaTek phones, kept up to date in 2027.

**General:** `Wuthering Waves config` `WuWa graphics optimization` `Android ini mod` `Vulkan shader cache` `increase WuWa FPS` `WuWa Engine.ini tweak` `DeviceProfiles.ini tutorial` `WuWa config Poco X6 Pro` `WuWa lag fix Android` `Mobile gaming performance` `Arglax WuWa` `wuwa config android` `wuwa config` `arglax` `wuwa` `config` `tweak wuwa` `wuwa configs` `mobile wuwa config` `mobile configs wuwa` `wuthering waves optimization` `fps boost wuwa` `unreal engine 4.27 config` `android fps boost` `dimensity 8300 optimization` `arglax tweaks` `wuwa optimization guide` `vulkan optimization` `low-end optimization wuwa` `client log decryptor` `log decryption`

**2027:** `wuwa config 2027` `wuthering waves config 2027` `wuwa mobile config 2027` `wuwa android config 2027` `wuthering waves android config 2027` `best wuwa config 2027` `best wuthering waves config 2027` `latest wuwa config 2027` `wuwa config january 2027` `wuwa config download 2027` `wuwa engine.ini 2027` `wuwa deviceprofiles.ini 2027` `wuwa fps boost 2027` `wuwa lag fix 2027` `wuwa stutter fix 2027` `wuwa low end config 2027` `wuwa potato config 2027` `wuwa high graphics config 2027` `wuwa best settings 2027` `wuwa render distance config 2027` `wuwa config snapdragon 2027` `wuwa config mediatek 2027` `wuwa config dimensity 2027` `wuwa config poco 2027` `wuwa config patcher 2027` `how to use wuwa config 2027` `鸣潮 画质配置 2027` `鳴潮 畫質設定 2027` `鳴潮 スマホ 設定 2027` `명조 모바일 설정 2027` `cấu hình wuwa 2027`

**Wuthering Waves 4.0:** `wuwa 4.0 config` `wuthering waves 4.0 config` `wuthering waves 4.0 android config` `wuwa 4.0 mobile config` `wuwa 4.0 engine.ini` `wuwa 4.0 deviceprofiles.ini` `wuwa 4.0 settings` `wuthering waves mobile config` `wuthering waves android config` `wuwa config download`

**FPS, lag and heating:** `wuwa fps boost android` `wuthering waves fps fix mobile` `wuwa stutter fix` `wuwa lag fix mobile` `wuwa overheating fix` `wuthering waves low end phone` `wuwa 8gb ram config` `wuwa potato config` `wuwa performance config` `wuwa best settings android` `wuwa frame generation android`

**Graphics:** `wuwa high graphics config` `wuwa ultra graphics mobile` `wuthering waves high visual config` `wuwa graphics settings android` `wuwa resolution scale` `wuwa game resizer` `wuwa black screen flickering fix`

**Phones and chips:** `wuwa config snapdragon` `wuwa config snapdragon 8 gen 3` `wuwa config snapdragon 8 elite` `wuwa config mediatek` `wuwa config dimensity 8300` `wuwa config dimensity 9300` `wuwa config mali` `wuwa config adreno` `wuwa config poco` `wuwa config xiaomi` `wuwa config samsung`

**Tools:** `wuwa config patcher` `wuwa mobile config patcher` `wuthering waves config patcher apk` `wuwa shizuku` `wuwa client.log decryptor` `wuwa forbidden cvars` `wuwa cvars list` `unreal engine 4 android cvars` `how to apply wuwa config android` `wuwa config no root`

**Other languages:** `鸣潮 4.0 画质配置` `鸣潮 安卓 优化` `鳴潮 4.0 畫質設定` `鳴潮 スマホ 軽量化` `명조 모바일 설정` `명조 최적화` `config wuwa android` `cấu hình wuwa android`

</details>
