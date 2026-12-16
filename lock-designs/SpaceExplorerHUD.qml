// Space Explorer Centered Orbital HUD lockscreen design for Omarchy Lockscreen Explorer.
// Designed for the 4-pane Observatory Viewports and seamless panoramas of
// ~/.config/omarchy/themes/space-explorer/.
// Edit here or with:
//   omarchy-shell lock editDesign my-spaceexplorerhud
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 27

  // Space Explorer Deep Cosmic Void & Cherenkov Cyan palette
  readonly property color voidFill: "#0b0e14"
  readonly property color voidGlass: Qt.rgba(11 / 255, 14 / 255, 20 / 255, 0.84)
  readonly property color voidScrim: Qt.rgba(11 / 255, 14 / 255, 20 / 255, 0.48)
  readonly property color shadowInk: Qt.rgba(5 / 255, 7 / 255, 11 / 255, 0.92)
  readonly property color cherenkovCyan: "#4cc9f0"
  readonly property color brightAurora: "#72efdd"
  readonly property color starlightSilver: "#e2e8f0"
  readonly property color zenithWhite: "#f8fafc"
  readonly property color telemetrySlate: "#64748b"
  readonly property color eventCrimson: "#e63946"

  // Clean geometric aerospace sans with graceful Linux fallback
  readonly property string displayFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["Montserrat", "Century Gothic", "Adwaita Sans", "Inter", "Liberation Sans", "DejaVu Sans"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return Style.font.family
  }

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  // Weather unit: defaults to Imperial (°F), synced to ~/.config/omarchy/shell.json
  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Active Omarchy wallpaper with subtle blur & gentle dimming so viewport mullions stay sharp
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.10
    dim: 0.14
    contrast: 0.0
    vignette: true
    vignetteTop: 0.18
    vignetteMiddle: 0.04
    vignetteBottom: 0.22
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Orbital HUD card
  Rectangle {
    id: headerCard
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(36, Math.min(78, lock.height * 0.062)))
    width: Math.max(headerStack.implicitWidth + 92, 370)
    height: headerStack.implicitHeight + 52
    radius: 22
    color: lock.voidScrim
    border.width: 1
    border.color: lock.withAlpha(lock.cherenkovCyan, 0.30)

    // Subtle top telemetry accent bar
    Rectangle {
      anchors.top: parent.top
      anchors.horizontalCenter: parent.horizontalCenter
      anchors.topMargin: 0
      width: 96
      height: 2
      radius: 1
      color: lock.cherenkovCyan
    }

    Column {
      id: headerStack
      anchors.centerIn: parent
      spacing: 8

      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        text: "OBSERVATORY HUD  //  ORBITAL TELEMETRY"
        textFormat: Text.PlainText
        color: lock.withAlpha(lock.cherenkovCyan, 0.78)
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.92)
        font.letterSpacing: 3.2
      }

      // Large geometric clock (wired to Lockscreen Explorer 12h/24h setting)
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.zenithWhite
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 8.2)
        font.weight: Font.Medium
        font.letterSpacing: 4
        layer.enabled: true
        layer.effect: MultiEffect {
          shadowEnabled: true
          shadowColor: lock.shadowInk
          shadowBlur: 0.9
          shadowScale: 1.02
          shadowVerticalOffset: 3
        }
      }

      // Uppercase spaced Cherenkov Cyan date
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        text: (lock.date("dddd") + "  •  " + lock.date("MMMM d")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.cherenkovCyan
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 1.35)
        font.weight: Font.DemiBold
        font.letterSpacing: 4.0
        layer.enabled: true
        layer.effect: MultiEffect {
          shadowEnabled: true
          shadowColor: lock.shadowInk
          shadowBlur: 0.85
          shadowScale: 1.03
          shadowVerticalOffset: 2
        }
      }

      // Single-line location-based weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 3
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.withAlpha(lock.starlightSilver, 0.92)
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 1.35)
        font.weight: Font.Normal
        font.letterSpacing: 1.8
        layer.enabled: true
        layer.effect: MultiEffect {
          shadowEnabled: true
          shadowColor: lock.shadowInk
          shadowBlur: 0.85
          shadowScale: 1.03
          shadowVerticalOffset: 2
        }
      }
    }
  }

  // 3. Centered Cherenkov Cyan glass pill password field & spaced uppercase username
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.11)
    spacing: 18

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 344
      height: 54
      radius: 27
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("Enter authorization key")
      color: lock.voidGlass
      textColor: lock.brightAurora
      mutedColor: lock.telemetrySlate
      accentColor: lock.brightAurora
      errorColor: lock.eventCrimson
      outlineColor: lock.activeInput ? lock.brightAurora : lock.cherenkovCyan
      outlineErrorColor: lock.eventCrimson
    }

    Binding {
      target: field.input
      property: "color"
      value: field.revealed ? lock.zenithWhite : lock.cherenkovCyan
    }

    Text {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      text: "◆  " + lock.userName.toUpperCase() + "  •  SPACE EXPLORER"
      textFormat: Text.PlainText
      color: lock.cherenkovCyan
      font.family: lock.monoFont
      font.pixelSize: Math.round(Style.font.baseSize * 1.15)
      font.weight: Font.DemiBold
      font.letterSpacing: 4.0
      layer.enabled: true
      layer.effect: MultiEffect {
        shadowEnabled: true
        shadowColor: lock.shadowInk
        shadowBlur: 0.9
        shadowScale: 1.04
        shadowVerticalOffset: 2
      }
    }
  }
}
