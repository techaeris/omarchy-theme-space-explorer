// Space Explorer Asymmetric Bottom-Left Telemetry lockscreen design for Omarchy Lockscreen Explorer.
// Designed for the 14 Featured Hero Cards of ~/.config/omarchy/themes/space-explorer/.
// Edit here or with:
//   omarchy-shell lock editDesign my-spaceexplorereditorial
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 24

  readonly property int margin: Math.round(Math.min(width, height) * 0.09)
  readonly property int fieldWidth: 310

  // Space Explorer Deep Cosmic Void & Cherenkov Cyan palette
  readonly property color voidFill: "#0b0e14"
  readonly property color voidGlass: Qt.rgba(11 / 255, 14 / 255, 20 / 255, 0.84)
  readonly property color shadowInk: Qt.rgba(5 / 255, 7 / 255, 11 / 255, 0.92)
  readonly property color cherenkovCyan: "#4cc9f0"
  readonly property color brightAurora: "#72efdd"
  readonly property color starlightSilver: "#e2e8f0"
  readonly property color zenithWhite: "#f8fafc"
  readonly property color telemetrySlate: "#64748b"
  readonly property color eventCrimson: "#e63946"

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

  // Active Omarchy wallpaper with minimal blur/dimming so Hero Card slices stay sharp
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.05
    dim: 0.08
    contrast: 0.0
    vignette: true
    vignetteTop: 0.10
    vignetteMiddle: 0.02
    vignetteBottom: 0.24
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 1. Top-Left Status Line: ◆ $USER · SPACE EXPLORER
  Row {
    anchors.left: parent.left
    anchors.top: parent.top
    anchors.margins: lock.margin
    opacity: lock.snapshotMode ? 0 : 1
    spacing: 10
    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.shadowInk
      shadowBlur: 0.85
      shadowScale: 1.03
      shadowVerticalOffset: 2
    }

    Text {
      text: "◆  " + lock.userName.toUpperCase()
      textFormat: Text.PlainText
      color: lock.cherenkovCyan
      font.family: lock.monoFont
      font.pixelSize: Style.font.subtitle
      font.weight: Font.DemiBold
      font.letterSpacing: 3
      anchors.verticalCenter: parent.verticalCenter
    }

    Text {
      text: "·  SPACE EXPLORER"
      textFormat: Text.PlainText
      color: lock.withAlpha(lock.starlightSilver, 0.72)
      font.family: lock.monoFont
      font.pixelSize: Style.font.subtitle
      font.letterSpacing: 3
      anchors.verticalCenter: parent.verticalCenter
    }
  }

  // 2. Top-Right Lock Status Badge
  Row {
    anchors.right: parent.right
    anchors.top: parent.top
    anchors.margins: lock.margin
    opacity: lock.snapshotMode ? 0 : 1
    spacing: 8
    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.shadowInk
      shadowBlur: 0.85
      shadowScale: 1.03
      shadowVerticalOffset: 2
    }

    Text {
      text: lock.fingerprintConfigured ? "󰆠" : "󰌾"
      textFormat: Text.PlainText
      color: lock.cherenkovCyan
      font.family: Style.font.family
      font.pixelSize: Style.font.subtitle
      anchors.verticalCenter: parent.verticalCenter
    }

    Text {
      text: lock.fingerprintConfigured
        ? lock.fingerprintHint(lock.tr("BIOMETRIC READY")).toUpperCase()
        : lock.tr("LOCKED")
      textFormat: Text.PlainText
      color: lock.withAlpha(lock.starlightSilver, 0.78)
      font.family: lock.monoFont
      font.pixelSize: Style.font.subtitle
      font.letterSpacing: 3
      anchors.verticalCenter: parent.verticalCenter
    }
  }

  // 3. Asymmetric Bottom-Left Telemetry Column
  Column {
    id: block
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.margin
    anchors.bottomMargin: Math.round(lock.margin * 0.78)
    spacing: 13

    // Large geometric clock
    Text {
      visible: !lock.hideTime
      text: lock.clock("HH:mm")
      textFormat: Text.PlainText
      color: lock.zenithWhite
      font.family: lock.displayFont
      font.pixelSize: Math.round(Style.font.baseSize * 8.4)
      font.weight: Font.Bold
      font.letterSpacing: 2
      lineHeight: 0.88
      layer.enabled: true
      layer.effect: MultiEffect {
        shadowEnabled: true
        shadowColor: lock.shadowInk
        shadowBlur: 1.0
        shadowScale: 1.04
        shadowVerticalOffset: 4
      }
    }

    // Vertical Cherenkov Cyan telemetry accent bar + Day / Full Date / Weather stack
    Row {
      visible: !lock.hideTime
      spacing: 16

      Rectangle {
        width: 4
        height: dateCol.implicitHeight
        radius: 2
        color: lock.cherenkovCyan
      }

      Column {
        id: dateCol
        spacing: 3

        Text {
          text: lock.date("dddd").toUpperCase()
          textFormat: Text.PlainText
          color: lock.starlightSilver
          font.family: lock.displayFont
          font.pixelSize: Math.round(Style.font.displayLarge * 0.90)
          font.weight: Font.DemiBold
          font.letterSpacing: 3
          layer.enabled: true
          layer.effect: MultiEffect {
            shadowEnabled: true
            shadowColor: lock.shadowInk
            shadowBlur: 0.9
            shadowScale: 1.03
            shadowVerticalOffset: 2
          }
        }

        Text {
          text: lock.date("d MMMM yyyy").toUpperCase()
          textFormat: Text.PlainText
          color: lock.cherenkovCyan
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.heading * 1.05)
          font.weight: Font.Medium
          font.letterSpacing: 2.0
          layer.enabled: true
          layer.effect: MultiEffect {
            shadowEnabled: true
            shadowColor: lock.shadowInk
            shadowBlur: 0.9
            shadowScale: 1.03
            shadowVerticalOffset: 2
          }
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.withAlpha(lock.starlightSilver, 0.86)
          font.family: lock.monoFont
          font.pixelSize: Style.font.heading
          font.letterSpacing: 1.2
          layer.enabled: true
          layer.effect: MultiEffect {
            shadowEnabled: true
            shadowColor: lock.shadowInk
            shadowBlur: 0.9
            shadowScale: 1.03
            shadowVerticalOffset: 2
          }
        }
      }
    }

    Item { width: 1; height: 6 }

    // Cherenkov Cyan glass pill password field
    PasswordField {
      id: field
      lock: lock
      width: lock.fieldWidth
      height: 48
      radius: 24
      outlineThickness: 2
      showLockGlyph: true
      shakeOnFail: true
      textAlignment: TextInput.AlignLeft
      placeholder: lock.tr("Password")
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

    // Subtle keybind hint (switches to Event-Horizon Crimson failed-attempt counter on error)
    Text {
      opacity: lock.snapshotMode ? 0 : 1
      text: lock.failedAttempts > 0
        ? lock.tr(lock.failedAttempts === 1 ? "1 failed attempt" : "%1 failed attempts").arg(lock.failedAttempts)
        : lock.tr("Enter to unlock  •  Esc to clear")
      textFormat: Text.PlainText
      color: lock.failedAttempts > 0 ? lock.eventCrimson : lock.withAlpha(lock.starlightSilver, 0.65)
      font.family: lock.monoFont
      font.pixelSize: Style.font.bodySmall
      font.letterSpacing: 1.2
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
