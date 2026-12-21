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
