# FFmpeg Video Merger
[![PyPI](https://img.shields.io/badge/-PyPI-blue.svg?logo=pypi&labelColor=555555&style=for-the-badge)](https://pypi.org/project/mergeclips "PyPI")

[//]: # ([![Python Version]&#40;https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2Fyt-dlp%2Fyt-dlp%2Frefs%2Fheads%2Fmaster%2Fpyproject.toml&style=for-the-badge&#41;]&#40;https://github.com/ringo-hoshii/ffmpegvideomerger/blob/master/pyproject.toml "Python Version"&#41;)

**⚠️WARNING⚠️**

**The project is in active development. It already has some basic functionality you would need to merge videos together but it requires ffmpeg to already be installed on your system and I have plans to change it in the future to lower the manual labor on the user.**

Pull requests are welcome.

> [!WARNING]
> As of right now the program can only merge videos that have the same resolution and FPS

---

# Installation

## Prerequirements

- `ffmpeg` installed on your system

## Linux

`pipx install mergeclips`

## Windows

`pip install mergeclips`

---

# For developers

## Installation
```bash
git clone https://github.com/ringo-hoshii/ffmpegvideomerger && cd ffmpegvideomerger && pip install -e .
```

## In case something doesn't work try

```bash
pip install -e .
```

It will pull the latest dependencies. If you're sure the problem is not on your end check existing issues and if there is no issue matching your circumstances create a new one and I will look at it as soon as I'm able to.

## TODO

### General
- install script for Windows that adds a context menu option for selected videos in file explorer
- set up GitHub Actions to publish it to PyPI automatically
- move internal files to a temporary location (don't create anything other than the output MP4 file in the working directory)
- for the context menu, open a file selector so that the user can name and place the output file wherever they want other than the working directory


### Configuration (config file and CLI parameters)
> [!NOTE]
> **Default values are bold**

#### General parameters
- save metadata files: **false**
- save subtitles files: **false**
- save logs: **false**
- include chapters: **true**
- include subtitles: **true**

#### Logging parameters
- date format: **"[%Y/%m/%d %H:%M:%S]"**

#### FFmpeg parameters
- encoding
  - text value that depends on FFmpeg's built-in parameters (see [details](#a-bit-of-an-issue))
- audio bitrate
  - **smart (uses the bitrate of the first video)**
  - Nk notation (192k, 256k...)
  - N notation (192000, 256000...)
- video bitrate (omitted unless specified by user. default: whatever FFmpeg chooses)

#### Encoding parameters
- quality (default: whatever FFmpeg chooses)
- crf
- preset

## A bit of an issue
FFmpeg has a huge number of parameters that would be hard to reimplement in my app so I will have to find a way to pass them through instead

<details>
  <summary>Example...</summary>
  
  ```
  Encoder h264_nvenc [NVIDIA NVENC H.264 encoder]:
    General capabilities: dr1 delay hardware
    Threading capabilities: none
    Supported hardware devices: cuda cuda
    Supported pixel formats: yuv420p nv12 p010le yuv444p p016le yuv444p16le bgr0 bgra rgb0 rgba x2rgb10le x2bgr10le gbrp gbrp16le cuda
h264_nvenc AVOptions:
  -preset            <int>        E..V....... Set the encoding preset (from 0 to 18) (default p4)
     default         0            E..V.......
     slow            1            E..V....... hq 2 passes
     medium          2            E..V....... hq 1 pass
     fast            3            E..V....... hp 1 pass
     hp              4            E..V.......
     hq              5            E..V.......
     bd              6            E..V.......
     ll              7            E..V....... low latency
     llhq            8            E..V....... low latency hq
     llhp            9            E..V....... low latency hp
     lossless        10           E..V.......
     losslesshp      11           E..V.......
     p1              12           E..V....... fastest (lowest quality)
     p2              13           E..V....... faster (lower quality)
     p3              14           E..V....... fast (low quality)
     p4              15           E..V....... medium (default)
     p5              16           E..V....... slow (good quality)
     p6              17           E..V....... slower (better quality)
     p7              18           E..V....... slowest (best quality)
  -tune              <int>        E..V....... Set the encoding tuning info (from 1 to 4) (default hq)
     hq              1            E..V....... High quality
     ll              2            E..V....... Low latency
     ull             3            E..V....... Ultra low latency
     lossless        4            E..V....... Lossless
  -profile           <int>        E..V....... Set the encoding profile (from 0 to 3) (default main)
     baseline        0            E..V.......
     main            1            E..V.......
     high            2            E..V.......
     high444p        3            E..V.......
  -level             <int>        E..V....... Set the encoding level restriction (from 0 to 62) (default auto)
     auto            0            E..V.......
     1               10           E..V.......
     1.0             10           E..V.......
     1b              9            E..V.......
     1.0b            9            E..V.......
     1.1             11           E..V.......
     1.2             12           E..V.......
     1.3             13           E..V.......
     2               20           E..V.......
     2.0             20           E..V.......
     2.1             21           E..V.......
     2.2             22           E..V.......
     3               30           E..V.......
     3.0             30           E..V.......
     3.1             31           E..V.......
     3.2             32           E..V.......
     4               40           E..V.......
     4.0             40           E..V.......
     4.1             41           E..V.......
     4.2             42           E..V.......
     5               50           E..V.......
     5.0             50           E..V.......
     5.1             51           E..V.......
     5.2             52           E..V.......
     6.0             60           E..V.......
     6.1             61           E..V.......
     6.2             62           E..V.......
  -rc                <int>        E..V....... Override the preset rate-control (from -1 to INT_MAX) (default -1)
     constqp         0            E..V....... Constant QP mode
     vbr             1            E..V....... Variable bitrate mode
     cbr             2            E..V....... Constant bitrate mode
     vbr_minqp       8388609      E..V....... Variable bitrate mode with MinQP (deprecated)
     ll_2pass_quality 8388609      E..V....... Multi-pass optimized for image quality (deprecated)
     ll_2pass_size   8388610      E..V....... Multi-pass optimized for constant frame size (deprecated)
     vbr_2pass       8388609      E..V....... Multi-pass variable bitrate mode (deprecated)
     cbr_ld_hq       8388610      E..V....... Constant bitrate low delay high quality mode
     cbr_hq          8388610      E..V....... Constant bitrate high quality mode
     vbr_hq          8388609      E..V....... Variable bitrate high quality mode
  -coder             <int>        E..V....... Coder type (from -1 to 2) (default default)
     default         -1           E..V.......
     auto            0            E..V.......
     cabac           1            E..V.......
     cavlc           2            E..V.......
     ac              1            E..V.......
     vlc             2            E..V.......
  -b_ref_mode        <int>        E..V....... Use B frames as references (from -1 to 2) (default -1)
     disabled        0            E..V....... B frames will not be used for reference
     each            1            E..V....... Each B frame will be used for reference
     middle          2            E..V....... Only (number of B frames)/2 will be used for reference
  -a53cc             <boolean>    E..V....... Use A53 Closed Captions (if available) (default true)
  -dpb_size          <int>        E..V....... Specifies the DPB size used for encoding (0 means automatic) (from 0 to INT_MAX) (default 0)
  -multipass         <int>        E..V....... Set the multipass encoding (from 0 to 2) (default disabled)
     disabled        0            E..V....... Single Pass
     qres            1            E..V....... Two Pass encoding is enabled where first Pass is quarter resolution
     fullres         2            E..V....... Two Pass encoding is enabled where first Pass is full resolution
  -ldkfs             <int>        E..V....... Low delay key frame scale; Specifies the Scene Change frame size increase allowed in case of single frame VBV and CBR (from 0 to 255) (default 0)
  -extra_sei         <boolean>    E..V....... Pass on extra SEI data (e.g. a53 cc) to be included in the bitstream (default true)
  -udu_sei           <boolean>    E..V....... Pass on user data unregistered SEI if available (default false)
  -intra-refresh     <boolean>    E..V....... Use Periodic Intra Refresh instead of IDR frames (default false)
  -single-slice-intra-refresh <boolean>    E..V....... Use single slice intra refresh (default false)
  -max_slice_size    <int>        E..V....... Maximum encoded slice size in bytes (from 0 to INT_MAX) (default 0)
  -constrained-encoding <boolean>    E..V....... Enable constrainedFrame encoding where each slice in the constrained picture is independent of other slices (default false)
  ```
</details>

