import subprocess
import os
import sys
# imports above
if getattr(sys, "frozen", False): # are we pyinstaller?
    base = os.path.dirname(sys.executable)
    print("Running from " + base + " as an executable.") # we are an executable
else:
    base = os.path.dirname(os.path.abspath(__file__))
    print("Running from " + base + " as a python script.") # we are not
try:
    run = os.listdir(os.path.join(base, "run"))
    if len(run) != 0: # if run contains files, do:
        print("run found!")
        if sys.platform != "win32": # if we arent on windows
            for app in run: # run every app, and run scripts with bash.
                if app.endswith(".sh"): subprocess.run(["bash", "run/" + app])
                else: subprocess.run("run/" + app)
        else: # otherwise...
            for app in run: # attempt to start every app.
                os.startfile(os.path.join(base, "run", app)) # ...throw an error
    else: # otherwise...
        print("Run not found.") # ...throw an error
        sys.exit(2)
except FileNotFoundError: # catch errors for not having an extras
    print("No run folder.")
    sys.exit(1)
print("runall has finished, exiting...")
sys.exit(0)