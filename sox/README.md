# SoX
Best way to find information on SoX is to read the manual page of SoX by running:
```bash
man sox
```
The PDF version of man page is provided for convenience.

## Installation:
```bash
sudo apt install sox libsox-fmt-mp3
```
## Examples:
+ Show audio information:
    ```bash
    $ soxi music.mp3

    Input File     : 'music.mp3'
    Channels       : 2
    Sample Rate    : 48000
    Precision      : 16-bit
    Duration       : 00:04:20.09 = 12484224 samples ~ 19506.6 CDDA sectors
    File Size      : 8.35M
    Bit Rate       : 257k
    Sample Encoding: MPEG audio (layer I, II or III)
    Comments       : 
    Title=Fade
    Artist=Alan Walker
    Year=20141119

    ```
+ Convert to `.wav`:
    ```bash
    $ sox music.mp3 music.wav
    sox WARN sox: 'music.wav' output clipped 27838 samples; decrease volume?
    ```
+ Play audio:
    ```bash
    $ play music.mp3
    play WARN alsa: can't encode 0-bit Unknown or not applicable

    music.mp3:

    File Size: 8.35M     Bit Rate: 257k
    Encoding: MPEG audio    Info: 20141119
    Channels: 2 @ 16-bit   
    Samplerate: 48000Hz      
    Replaygain: off         Artist: Alan Walker
    Duration: 00:04:20.09  Title: Fade

    In:4.79% 00:00:12.46 [00:04:07.63] Out:598k  [!=====|=====!] Hd:0.0 Clip:29       
    ```
+ Draw spectrogram:
    ```bash
    $ sox music.wav -n spectrogram -o sp-img.png
    ```
## Sources:
+ [Official SoX document (same as man page)](https://sox.sourceforge.net/sox.html)
+ [Unofficial doc on SoX](https://arielvb.readthedocs.io/en/latest/docs/commandline/sox.html)