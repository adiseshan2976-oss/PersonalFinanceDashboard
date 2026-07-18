import subprocess


def get_voice_input():

    script = """

    tell application "System Events"

        keystroke "d" using {command down}

        delay 5

        key code 36

    end tell

    """


    try:

        result = subprocess.run(
            [
                "osascript",
                "-e",
                script
            ],
            capture_output=True,
            text=True
        )


        return result.stdout.strip()


    except:

        return ""