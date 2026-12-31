import argparse
import sys

from merger import *
from tqdm import tqdm
from typing_extensions import deprecated
from importlib.metadata import version, PackageNotFoundError

APPNAME = "ffmpegvideomerger"
APPPYPINAME = "mergeclips"
APPAUTHOR = "wantapples"

# USER-DEFINED CONSTANTS:

# STARTDATE = ""
ENDDATE = ""
STARTDATE = "2026/9/9"
# ENDDATE = "2026/7/31"
# VIDEOSFROM = "D:\\Videos\\NVIDIATEST\\"
VIDEOSFROM = "D:\\Videos\\NVIDIA\\"
# VIDEOSTO = "D:\\Videos\\NVIDIAOUTPUT\\"
# VIDEOSTO = "E:\\Videos\\NVIDIA\\"
VIDEOSTO = "D:\\Desktop\\dasdasd"


# INTERNAL CONSTANTS:

DEFAULT_START_DATE = dt.datetime(1, 1, 1)
DEFAULT_END_DATE = dt.datetime(9999, 12, 31)
GLOBAL_COUNT = 0
FFMPEG_INPUT_FILE = "ffmpeg_input_list.txt"
SCRIPT_WORKING_DIRECTORY = os.getcwd()

# CONSTANTS END


if not STARTDATE or STARTDATE == "":
    STARTDATE = DEFAULT_START_DATE
else:
    STARTDATE = dt.datetime.strptime(STARTDATE, "%Y/%m/%d")

if not ENDDATE or ENDDATE == "":
    ENDDATE = DEFAULT_END_DATE
else:
    ENDDATE = dt.datetime.strptime(ENDDATE, "%Y/%m/%d")

def amerge():
    videolist = get_all_videos_in_subfolders(VIDEOSTO+"backup")
    tmpoutput = []
    with tqdm(videolist, file=sys.stdout, position=0, leave=True) as mytqdm:
        for i in mytqdm:
            foldername = os.path.basename(re.match("^(.*) \\d{4}\\.\\d{2}\\.\\d{2}.*$", i).group(1))
            outputfile = VIDEOSFROM+foldername+"\\"+os.path.basename(i)
            ffmpegstring = f"ffmpeg -y -i \"{i}\" -c:v copy -c:a aac -ac 2 -filter_complex amerge=inputs=2 \"{outputfile}\""
            mytqdm.set_description(outputfile)
            tqdm.write(outputfile)
            objrun = subprocess.run(ffmpegstring, stderr=subprocess.STDOUT, stdout=subprocess.PIPE, check=True)
            tmpoutput.append(objrun.stdout)
    return

def amix():
    videolist = get_all_videos_in_subfolders(VIDEOSTO+"backup")
    tmpoutput = []
    with tqdm(videolist, file=sys.stdout, position=0, leave=True) as mytqdm:
        for i in mytqdm:
            foldername = os.path.basename(re.match("^(.*) \\d{4}\\.\\d{2}\\.\\d{2}.*$", i).group(1))
            outputfile = VIDEOSFROM+foldername+"\\"+os.path.basename(i)
            ffmpegstring = f"ffmpeg -y -i \"{i}\" -c:v copy -c:a aac -b:a 196k -filter_complex \"[0:a]amix=inputs=2[aout]\" -map 0:v -map \"[aout]\" -map_metadata 0 \"{outputfile}\""
            mytqdm.set_description(outputfile)
            objrun = subprocess.run(ffmpegstring, stderr=subprocess.STDOUT, stdout=subprocess.PIPE, check=True)
            tqdm.write(outputfile)
            tmpoutput.append(objrun.stdout)
    return

@deprecated("unused and it creates an ffprobe_output.txt file in an unexpected location")
def genffprobe(videossplitbydate):
    abc = Path(SCRIPT_WORKING_DIRECTORY) / "ffprobe_output.txt"
    with open(abc, "wb") as f:
        for i in videossplitbydate[0]:
            f.write(f"{i}\n".encode("utf-8"))
            ffprobe_string = ["ffprobe", i]
            fff = subprocess.run(ffprobe_string, stderr=subprocess.STDOUT, stdout=subprocess.PIPE)
            f.write(fff.stdout)
            f.write("\n".encode("utf-8"))

def strip_folder_name_from_merged_clips(videolist: list[str], working_directory: str):
    os.chdir(working_directory)
    for i in videolist:
        newname = re.search(r"^.*(\d{4}_\d{2}_\d{2}\.mp4)$", os.path.basename(i)).group(1)
        os.rename(os.path.basename(i), newname)

def main(argv=None):
    try:
        __version__ = version(APPPYPINAME)
    except PackageNotFoundError:
        __version__ = "unknown"

    parser = argparse.ArgumentParser(description="Merge video clips into one MP4 file.", prog="mergeclips", epilog=f"Version: {__version__}\n")
    parser.add_argument("clips", nargs="+", help="Input video clips, in merge order")
    parser.add_argument("-o", "--output", required=False, help="Output video path")
    parser.add_argument("-v", "--version", action="version", version=__version__)

    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        parser.print_help()
        return 0

    args = parser.parse_args(argv)

    missing_clips = [clip for clip in args.clips if not os.path.isfile(clip)]
    if missing_clips:
        parser.error("input file(s) not found: " + ", ".join(missing_clips))

    for i in range(len(args.clips)):
        if not os.path.isabs(args.clips[i]):
            args.clips[i] = os.path.join(SCRIPT_WORKING_DIRECTORY, args.clips[i])

    output_path = None
    if args.output:
        if os.path.isabs(args.output):
            output_path = args.output
        else:
            output_path = os.path.join(VIDEOSTO, args.output)
    else:
        indexfile = os.path.join(VIDEOSTO, "index.txt")
        last_index = None
        filecontents = ""
        Path(indexfile).touch()
        with open(indexfile, "r+") as f:
            filecontents = f.read()
            if filecontents == "":
                f.write(str(0))
            else:
                last_index = int(filecontents)
                output_path = os.path.join(VIDEOSTO, str(last_index+1)+".mp4")
                f.seek(0)
                f.truncate()
                f.write(str(last_index+1))

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    merge_clips(args.clips, output_path, merge_2_audio_tracks=False,
                audio_encoding="aac", video_encoding="av1_nvenc")
    return 0

if __name__ == "__main__":
    main()
