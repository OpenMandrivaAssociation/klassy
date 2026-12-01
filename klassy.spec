Name:		klassy
Version:	6.7.3
Release:	1
Source0:	https://github.com/paulmcauley/klassy/archive/v%{version}/%{name}-%{version}.tar.gz
Summary:	Highly customizable theming for the KDE Plasma desktop
URL:		https://github.com/paulmcauley/klassy
License:	GPL-2.0-or-later
Group:		Graphical Desktop/KDE

BuildSystem:	cmake
BuildOption:    -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=OFF -DKDE_INSTALL_USE_QT_SYS_PATHS=ON

BuildRequires:	extra-cmake-modules
BuildRequires:	appstream
BuildRequires:	qt5-qtbase-devel
BuildRequires:  cmake(KF5Config)
BuildRequires:  cmake(KF5ConfigWidgets)
BuildRequires:  cmake(KF5CoreAddons)
BuildRequires:  cmake(KF5FrameworkIntegration)
BuildRequires:  cmake(KF5GuiAddons)
BuildRequires:  cmake(KF5I18n)
BuildRequires:  cmake(KF5IconThemes)
BuildRequires:  cmake(KF5Kirigami2)
BuildRequires:  cmake(KF5WindowSystem)
BuildRequires:  cmake(Qt5DBus)
BuildRequires:  cmake(Qt5Quick)
BuildRequires:  cmake(Qt5Widgets)
BuildRequires:  cmake(Qt5X11Extras)
BuildRequires:  cmake(KDecoration3)
BuildRequires:  cmake(KF6ColorScheme)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6FrameworkIntegration)
BuildRequires:  cmake(KF6GuiAddons)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6IconThemes)
BuildRequires:  cmake(KF6KCMUtils)
BuildRequires:  cmake(KF6KirigamiPlatform)
BuildRequires:  cmake(KF6WindowSystem)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Xml)
BuildRequires:  cmake(Qt6QmlCore)
BuildRequires:  cmake(Qt6QmlNetwork)
BuildRequires:  qt6-qtbase-theme-gtk3

%description
Highly customizable theming for the KDE Plasma desktop.
Enable it in System Settings, under Appearance, as a global
theme or for window decorations, application style, and icons.

%prep
%autosetup -p1

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%{_bindir}/%{name}-settings
%{_libdir}/cmake/Klassy
%{_libdir}/libklassycommon*
%{_libdir}/qt5/plugins/styles/klassy5.so
%{_libdir}/qt6/plugins/kstyle_config/klassystyleconfig.so
%{_libdir}/qt6/plugins/org.kde.kdecoration3.kcm/kcm_klassydecoration.so
%{_libdir}/qt6/plugins/org.kde.kdecoration3.kcm/klassydecoration
%{_libdir}/qt6/plugins/org.kde.kdecoration3/org.kde.klassy.so
%{_libdir}/qt6/plugins/styles/klassy6.so
%{_iconsdir}/klassy-dark
%{_iconsdir}/klassy
%{_iconsdir}/hicolor/scalable/apps/klassy-settings.svgz
%{_datadir}/kstyle/themes/%{name}.themerc
%{_datadir}/plasma/desktoptheme/klassy-light
%{_datadir}/plasma/desktoptheme/klassy-dark
%{_datadir}/plasma/layout-templates/*
%{_datadir}/plasma/look-and-feel/*
%{_datadir}/applications/kcm_klassydecoration.desktop
%{_datadir}/applications/klassy*
%{_datadir}/color-schemes/Klassy*
%{_datadir}/color-schemes/Opal*
%{_datadir}/config.kcfg/klassy*
%{_datadir}/locale/*/LC_MESSAGES/klassy*
