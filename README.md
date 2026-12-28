# Vira:  Fira code 6.2 + Vazir Code 1.1.2

Vira combines Fira Code for Latin characters with Vazir Code for Persian (Farsi) characters. The two scripts have different cell widths in the original Vira. Vira Mono uses the same cell width for both.

## Features

- **Ligatures**: Enjoy the beautiful ligatures of Fira Code for an enhanced coding experience.
- **Persian Support**: Properly render Persian (Farsi) characters using Vazir Code.
- **Monospaced option**: Vira Mono uses a common cell width for Latin and Persian letters and digits.
- **Open Source**: Licensed under the SIL Open Font License, making it free to use and distribute.

## Manual Installation
1. Download the latest release from the Releases page.
2. Extract the ZIP file.
3. Install the font files on your system:
	- Windows: Select all font files, right-click, and choose 'Install'.
	- macOS: Open each font file and click 'Install Font'.
	- Linux: Copy the font files to ~/.fonts or /usr/share/fonts.

## Usage

After installation, you can select Vira as your default font in your text editor or IDE. The font will be listed as "Vira" in the font selection menu.

For terminal font pickers that only show monospaced fonts, install [ViraMono-Regular.ttf](src/ViraMono-Regular.ttf) and select **Vira Mono**. On Linux, run these commands from the repository root, then reopen the application:

```sh
mkdir -p ~/.local/share/fonts
cp src/ViraMono-Regular.ttf ~/.local/share/fonts/
fc-cache -f
```

To rebuild Vira Mono from `src/vira.ttf`, install the Python package `fonttools` and run `python3 scripts/build_mono.py`.

## Acknowledgements

- [Fira Code](https://github.com/tonsky/FiraCode) by Nikita Prokopov.
- [Vazir Code](https://github.com/rastikerdar/vazir-code-font) by Rastikerdar.
