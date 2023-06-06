# GStreamer

## Installation on Ubuntu or Debian
```bash
sudo apt-get install libgstreamer1.0-dev libgstreamer-plugins-base1.0-dev \
libgstreamer-plugins-bad1.0-dev gstreamer1.0-plugins-base gstreamer1.0-plugins-good \
gstreamer1.0-plugins-bad gstreamer1.0-plugins-ugly gstreamer1.0-libav gstreamer1.0-tools \
gstreamer1.0-x gstreamer1.0-alsa gstreamer1.0-gl gstreamer1.0-gtk3 gstreamer1.0-qt5 gstreamer1.0-pulseaudio
```

(From https://gstreamer.freedesktop.org/documentation/installing/on-linux.html?gi-language=c)

## Building codes
```c
gcc example1.c -o example1 `pkg-config --cflags --libs gstreamer-1.0` 
```

### Example0:
`gst-inspect-1.0` is a very useful tool to inspect gstreamer pipeline elements and documentations. Run it as:
```bash
gst-inspect-1.0 hlssink
```

### Example1 pipeline:
```bash
$ gst-launch-1.0 playbin uri=file:///home/nima/Desktop/material/gstreamer/test_video.mp4
```

### Example2 pipeline:
```bash
gst-launch-1.0 videotestsrc pattern=0 ! autovideosink
```

## Sources
- [GStreamer tutorial](https://gstreamer.freedesktop.org/documentation/tutorials/index.html?gi-language=c)
		


