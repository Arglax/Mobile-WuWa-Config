# Configs for Wuthering Waves Version 4.0 (4.0.0b)

## What's new

- **Stable B is new:** sharper rocks, leaves and textures, with reflections on.
- **Stable A** builds on B and keeps trees, plants and land detailed farther away.
- **High-Visual** builds on A with the strongest detail settings, a longer loading range, and better reflections, light and skin.
- **Stable C** is a lighter version of the new Stable B.
- **Performance 1 and Potato** have no grass and no shadows, for more FPS. **Performance 2** stays the heavier one.

> [!WARNING]
> **Performance 1 may ask you to download the SD pack** if you have HD installed. To keep HD, delete its `DeviceProfiles.ini` and remove the `dp.Override` line in `Engine.ini`.

> [!TIP]
> **Want the world to load farther away?** Game version 4.0 cut the loading range. High-Visual raises it with `wp.Runtime.PlannedLoadingRangeScaleExtra=3`. It cost about 12 FPS at Medium resolution on a Poco X6 Pro. If the game stutters in new areas, lower it to `1.5` or delete that line in `Engine.ini`. You can add the same line to other configs under `[SystemSettings]` if your phone has enough RAM. Thanks to Will.Of.D and Brandy for sharing it.

> [!IMPORTANT]
> **Snapdragon or MediaTek?** Each uses a different profile name. The notes inside the config files show which one to use and where to change it.

> [!NOTE]
> **Stable C always uses SD graphics.** To turn that off, delete its `DeviceProfiles.ini` and remove the `dp.Override` line in `Engine.ini`.

## Stable Configs

| Config | Best for | RAM | Resource pack |
|---|---|---|---|
| Stable A | High-end phones | 12GB | HD (recommended) or SD |
| Stable B | Mid-range phones | 12GB | HD or SD |
| Stable C | Low-end phones | 8GB | SD |

> [!TIP]
> Use the SD pack if your phone has 8GB RAM or an AnTuTu score below 1.2 million.

## Performance Configs

| Config | What you get | RAM |
|---|---|---|
| Config_1 | Sharp characters, no shadows, little to no reflections | 8GB |
| Config_2 | Close to the default look, with smoother edges | 12GB |
| Potato Config | For phones that struggle to run the game | Around 8GB |

## High-Visual Configs

| Config | What you get | RAM |
|---|---|---|
| High-Visual | The most detail, best reflections and light | 16GB |
| Z_Experimental | Try this if High-Visual gives you problems | 12GB |

## How they look

<details>
<summary><b>Click to see the longer loading range</b></summary>
<br>

| Loading range as the game sets it | High-Visual with the longer range |
|---|---|
| <img src="https://raw.githubusercontent.com/Arglax/Mobile-WuWa-Config/main/.github/images/4.0.0b/range-before.jpg" alt="Bare far hills"> | <img src="https://raw.githubusercontent.com/Arglax/Mobile-WuWa-Config/main/.github/images/4.0.0b/range-after.jpg" alt="Grass on the far hills"> |

</details>

<details>
<summary><b>Click to see how each config looks</b></summary>
<br>

| High-Visual | Stable A |
|---|---|
| <img src="https://raw.githubusercontent.com/Arglax/Mobile-WuWa-Config/main/.github/images/4.0.0b/high-visual.jpg" alt="High-Visual"> | <img src="https://raw.githubusercontent.com/Arglax/Mobile-WuWa-Config/main/.github/images/4.0.0b/stable-a.jpg" alt="Stable A"> |
| **Stable B** | **Stable C** |
| <img src="https://raw.githubusercontent.com/Arglax/Mobile-WuWa-Config/main/.github/images/4.0.0b/stable-b.jpg" alt="Stable B"> | <img src="https://raw.githubusercontent.com/Arglax/Mobile-WuWa-Config/main/.github/images/4.0.0b/stable-c.jpg" alt="Stable C"> |
| **Performance 2** | **Performance 1** |
| <img src="https://raw.githubusercontent.com/Arglax/Mobile-WuWa-Config/main/.github/images/4.0.0b/performance-2.jpg" alt="Performance 2"> | <img src="https://raw.githubusercontent.com/Arglax/Mobile-WuWa-Config/main/.github/images/4.0.0b/performance-1.jpg" alt="Performance 1"> |
| **Potato** | |
| <img src="https://raw.githubusercontent.com/Arglax/Mobile-WuWa-Config/main/.github/images/4.0.0b/potato.jpg" alt="Potato"> | |

Same spot and same in-game time on a Poco X6 Pro. High-Visual, Stable A and Stable B are at Ultra High resolution. Stable C, both Performance configs and Potato were photographed with their `Engine.ini` only, where the game does not go above Medium.

</details>

## Community Configs

| Config | Best for | RAM | Remarks |
|---|---|---|---|
| Siesta | Mid-range MediaTek phones | 8GB | Outdated |
| Kodoupulse LowEnd | Low-end phones. May crash on 8GB or less | 8GB to 12GB | Outdated |

> [!WARNING]
> Community configs are not updated for Version 4.0 yet, so they may not work properly.
>
> **Mythos Overdrive** was dropped from the package because it has not been updated for a long time. You can still find it in the [Old Configs](https://github.com/Arglax/Mobile-WuWa-Config/tree/v4-0-0a/misc/Old%20Configs/Mythos%20Overdrive%20Config) folder.

---

🙏 Thanks to everyone who tested, reported issues and shared configs. Full credits are in the README.
