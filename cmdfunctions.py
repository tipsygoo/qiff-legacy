import subprocess

from utilities.formatting import Text


class CMD(object):

  def __init__(self):
    pass

  def Call(commands, wd = False):

    if commands:

      cmdErrorFlag = []

      for cmd in commands:

        if wd:

          errorFlag = subprocess.call(cmd, cwd = wd)

        else:

          errorFlag = subprocess.call(cmd)

        cmdErrorFlag.append((cmd, errorFlag))

      for error in cmdErrorFlag:

        if error[1] :

          print(Text.RED + 'error: Command: ' + ''.join(error[0]) + 'returned an error' + Text.END) 
          return False

      return True

    print(Text.RED + 'error: No commands to execute' + Text.END)
    return False

  def Popen(commands, wd = False):

    if commands:

      for cmd in commands:

        if wd:

          p = subprocess.Popen(cmd, cwd = wd , stdout = subprocess.PIPE, stderr = subprocess.PIPE)

        else:

          p = subprocess.Popen(cmd, stdout = subprocess.PIPE, stderr = subprocess.PIPE)

        response = p.communicate()

        returncode = p.returncode

      return response, returncode

    print(Text.RED + 'error: No commands to execute' + Text.END)
    return False

