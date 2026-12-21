githubAppListUser = 'ma1co'
githubAppListRepo = 'OpenMemories-AppList'
docsUrl = 'https://openmemories.readthedocs.io'
# Extra app entries merged into the online list. Bundled with the app so apps
# that are not in the upstream list (or that need a pinned release tag) can be
# offered in the GUI as well.
extraAppListFile = 'extra-apps.yaml'
# Apps from the online list that should not be offered in the GUI. PMCADemo
# (a demo app) is hidden because this fork offers the stripped-down
# "HDMI 监视器" build of it instead.
excludedAppPackages = (
 'com.github.ma1co.pmcademo.app',
)
# Chinese display names appended to app names in the GUI list as "Name（中文名）".
# Apps whose name is already Chinese (e.g. HDMI 监视器) are not listed here and
# keep their name unchanged.
appChineseNames = {
 'com.github.ma1co.openmemories.tweak': '设置增强',
 'com.github.ma1co.openmemories.appstore': '应用商店',
 'org.bostwickenator.dofmath': '景深计算',
 'org.bostwickenator.googlephotos': '谷歌相册上传',
 'org.bostwickenator.ftpuploader': 'FTP 上传',
 'com.obsidium.focusbracket': '对焦包围',
 'com.obsidium.bettermanual': '手动拍摄增强',
 'com.jonasjuffinger.timelapse': '延时摄影',
 'com.github.LubikR.synologyuploader': '群晖上传',
 'info.schnatterer.pmcaFilesystemServer': '文件系统服务',
 'com.voxivoid.recipelab': '色彩配方',
}
