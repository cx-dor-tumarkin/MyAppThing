from step4 import step4
import re
def step3(cmd):
    cmd = "notepad " + re.sub('[^0-9a-zA-Z]+', '', cmd)
    step4(cmd)
