<div align="center">
<img src="starblitz-icon.png" alt="Starblitz Assault Logo" width="200"/>
</div>
<div align="center">
<h1 style="border-bottom: none;">STARBLITZ ASSAULT</h1>
</div>

## Preview

[![Watch the video](https://img.youtube.com/vi/YEJyiOIQ3wY/hqdefault.jpg)](https://youtu.be/YEJyiOIQ3wY)

Click to watch on YouTube.

## Overview

Starblitz Assault is a high-intensity side-scrolling survival wave shooter where players pilot the advanced Starblitz fighter through hostile alien-infested galaxies. As humanity's last defense against cosmic annihilation, you'll navigate bullet-storm chaos, upgrade devastating weapons, and face off against a massive boss in this adrenaline-fueled arcade experience.

The game features:

- Fast-paced side-scrolling shooter gameplay with smooth, responsive controls
- Multiple enemy types with unique attack patterns and behaviors
- A spectacular boss battle with multi-phase challenge
- Dynamic backgrounds with parallax scrolling effects
- Progressive difficulty scaling to maintain challenge
- Extensive powerup system with 11 different upgrade types
- A modern pixel art aesthetic with fluid animations

## Feel The Vibes

This entire game was vibe coded — stitched together by instinct, stubbornness, scotch, and a string of late-night hunches. No Gantt charts. No scrum boards.  Just vibes.

## Contributors

### Meat-Based Leadership
[github.com/psykadel](https://github.com/psykadel)

### Robot Servants
This game was created with assistance from the following digital co-vibers:

| Role | Robo-servant |
|------|-------------|
| **Creative Code Development** | Anthropic Claude Sonnet 3.7 |
| **Bug Fixes & Optimization** | Google Gemini 2.5 Experimental |
| **Sprite & Visual Design** | OpenAI GPT-4o Native Image Generation |
| **Soundtrack Generation** | Udio |
| **Sound Effects Creation** | ElevenLabs |

### Third Parties

Starblitz Assault comes to life thanks to Pygame, a Python game dev toolkit that vibes hard with retro energy and modern flexibility.

## Installation

### Pre-built Releases (Recommended)

For Windows and macOS users, we provide pre-built releases that don't require Python installation:

1. Visit the [Releases](https://github.com/psykadel/StarblitzAssault/releases) section of this repository.
2. Download the appropriate file for your system.
3. Follow the simple instructions in the release notes.

### From Source

Python 3.11 or later is required.

```bash
# Clone the repository
git clone https://github.com/psykadel/StarblitzAssault.git
cd StarblitzAssault

# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py
```

## Build

With the virtual environment active, run `bash dist/build_mac.sh` on macOS or `dist\build_windows.bat` in Windows Command Prompt from the project root. Both scripts use the included icons.

If you change `starblitz-icon.png`, run `python utilities/icon_maker.py` to regenerate the Windows icon. On macOS this also regenerates the Mac icon using `iconutil`.

## Gameplay

### Controls

- **Arrow Keys**: Navigate your ship
- **Space**: Fire weapons
- **B**: Deploy Scatter Bomb (when available)
- **M**: Toggle music pause/play
- **+/-**: Adjust music volume
- **ESC**: Quit the game

## License & Attributions

This project is licensed under the MIT License - see the LICENSE file for details.

**Music**   
"Created with Udio" – generated on Udio (free tier) under its attribution policy. 
 
**Sound Effects**   
"Audio generated via elevenlabs.io / 11.ai" – created with ElevenLabs (free tier) under its attribution policy.

**NumPy**  
Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). *Array programming with NumPy*. _Nature_, 585(7825), 357–362. [https://doi.org/10.1038/s41586-020-2649-2](https://doi.org/10.1038/s41586-020-2649-2)

**Pydub**  
Robertson, J. (2021). *Pydub (Version 0.25.1)* [Computer software]. [https://github.com/jiaaro/pydub](https://github.com/jiaaro/pydub)

**Pygame**  
Pygame Community. (2025). *Pygame (Version 2.6.1)* [Computer software]. [https://www.pygame.org/](https://www.pygame.org/)

**PyInstaller**  
PyInstaller Development Team. (2025). *PyInstaller (Version 6.13.0)* [Computer software]. [https://pyinstaller.org/](https://pyinstaller.org/)
