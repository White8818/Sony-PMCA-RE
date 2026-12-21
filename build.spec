# This file is used by other spec files

import os, shutil, subprocess, sys

excludes = ['bz2', 'cffi', 'Crypto', 'doctest', 'ftplib', 'gmpy', 'gmpy2', 'lzma', 'M2Crypto', 'numpy', 'py_compile', 'tack', 'tarfile', 'tracemalloc']
if sys.platform != 'win32':
 excludes.append('pmca.usb.driver.windows')
if sys.platform != 'darwin':
 excludes.append('pmca.usb.driver.osx')

# Get version from git (or from PMCA_VERSION, used for custom/fixed builds)
version = os.environ.get('PMCA_VERSION') or subprocess.check_output(['git', 'describe', '--always', '--tags']).decode('ascii').strip()
with open('frozenversion.py', 'w') as f:
 f.write('version = "%s"' % version)

# Generate filename
suffix = {'linux2': '-linux', 'win32': '-win', 'darwin': '-osx'}
output += '-' + version + suffix.get(sys.platform, '')

# Analyze files
binaries = []
libusbPath = os.environ.get('PMCA_LIBUSB')
if libusbPath and os.path.exists(libusbPath):
 binaries.append((libusbPath, '.'))
a = Analysis([input], excludes=excludes, datas=[('certs/*', 'certs'), ('extra-apps.yaml', '.')], binaries=binaries)
a.datas = [d for d in a.datas if not (d[0].startswith('certifi') and not d[0].endswith('cacert.pem'))]
a.datas += Tree('updatershell/fdat', 'updatershell/fdat')

# Generate executable
# Build in onedir mode: the runtime lives next to the executable instead of being
# packed into it. Onefile builds have to unpack ~350 files into a temp dir on every
# launch and run a bootloader parent + GUI child process, which makes the dock icon
# flash twice and delays the first window.
pyz = PYZ(a.pure, a.zipped_data)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name=output, console=console)
coll = COLLECT(exe, a.binaries, a.zipfiles, a.datas, name=output)
if sys.platform == 'darwin' and not console:
 appName = os.environ.get('PMCA_APP_NAME') or output
 dmgName = os.environ.get('PMCA_DMG_NAME') or output
 app = BUNDLE(coll, name=appName+'.app', icon=os.path.join(os.getcwd(), 'icon.icns'), version=version,
              bundle_identifier='com.pmca.helper',
              info_plist={'CFBundleDisplayName': appName, 'CFBundleName': appName})
 # Stage the app next to an /Applications symlink for drag-and-drop install
 stageDir = os.path.join(os.getcwd(), 'dmg-stage')
 if os.path.exists(stageDir):
  shutil.rmtree(stageDir)
 os.makedirs(stageDir)
 shutil.move(app.name, stageDir)
 os.symlink('/Applications', os.path.join(stageDir, 'Applications'))
 subprocess.check_call(['hdiutil', 'create', '-ov', '-volname', appName, DISTPATH+'/'+dmgName+'.dmg', '-srcfolder', stageDir])
 shutil.rmtree(stageDir)

os.remove('frozenversion.py')
