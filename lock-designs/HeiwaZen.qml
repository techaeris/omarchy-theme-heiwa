// HEIWA (平和) Asymmetric Right-Aligned Zen lockscreen design for Omarchy Lockscreen Explorer.
// Crafted to align cleanly over the right-hand typography panel of the odd Offset Framed
// HEIWA wallpapers, featuring a signature Vermilion Hanko seal clock wrapper.
// Edit here or with:
//   omarchy-shell lock editDesign my-heiwazen
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 16

  readonly property int margin: Math.round(Math.min(width, height) * 0.065)
  readonly property int panelWidth: Math.min(390, Math.round(width * 0.30))

  // HEIWA Japanese Serenity palette
  readonly property color midnightInk: "#12131a"
  readonly property color cedarGlass: Qt.rgba(25 / 255, 24 / 255, 29 / 255, 0.86)
  readonly property color hankoScrim: Qt.rgba(18 / 255, 19 / 255, 26 / 255, 0.84)
  readonly property color shadowInk: Qt.rgba(7 / 255, 7 / 255, 11 / 255, 0.92)
  readonly property color washiWhite: "#ede8df"
  readonly property color pureWashi: "#fcfaf6"
  readonly property color lanternAmber: "#e8924b"
  readonly property color hinokiGold: "#d9a752"
  readonly property color brightHinoki: "#e8bd78"
  readonly property color cedarBark: "#8c6239"
  readonly property color toriiVermilion: "#c84630"
  readonly property color brightVermilion: "#e0533c"
  readonly property color slateMuted: "#6b6d7c"

  readonly property string serifFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["Noto Serif Display", "Noto Serif", "Garamond", "Georgia", "Liberation Serif"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return Style.font.family
  }

  readonly property string jpFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["Noto Serif CJK JP", "Noto Sans CJK JP", "Yu Gothic"]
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

  // 1. Minimal blur/dimming so the left-hand framed Japanese woodblock artwork remains crisp
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.03
    dim: 0.06
    contrast: 0.0
    vignette: true
    vignetteTop: 0.08
    vignetteMiddle: 0.02
    vignetteBottom: 0.20
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Top-Right Quiet Lock Status Badge
  Row {
    anchors.right: parent.right
    anchors.top: parent.top
    anchors.rightMargin: lock.margin
    anchors.topMargin: Math.round(lock.margin * 0.72)
    opacity: lock.snapshotMode ? 0 : 1
    spacing: 8
    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.shadowInk
      shadowBlur: 0.85
      shadowVerticalOffset: 2
    }

    Text {
      text: lock.fingerprintConfigured ? "󰆠" : "󰌾"
      textFormat: Text.PlainText
      color: lock.lanternAmber
      font.family: Style.font.family
      font.pixelSize: Style.font.subtitle
      anchors.verticalCenter: parent.verticalCenter
    }

    Text {
      text: lock.fingerprintConfigured
        ? lock.fingerprintHint(lock.tr("BIOMETRIC READY")).toUpperCase()
        : lock.tr("LOCKED")
      textFormat: Text.PlainText
      color: lock.withAlpha(lock.washiWhite, 0.80)
      font.family: lock.monoFont
      font.pixelSize: Style.font.subtitle
      font.letterSpacing: 3
      anchors.verticalCenter: parent.verticalCenter
    }
  }

  // 3. Asymmetric Right-Hand Zen Typography & Vermilion Hanko Seal Clock Column
  Column {
    id: zenColumn
    anchors.right: parent.right
    anchors.verticalCenter: parent.verticalCenter
    anchors.rightMargin: Math.round(lock.width * 0.055)
    width: lock.panelWidth
    spacing: 18

    // Vermilion Hanko Seal Clock Wrapper
    Rectangle {
      id: hankoClockBox
      visible: !lock.hideTime
      anchors.horizontalCenter: parent.horizontalCenter
      width: lock.panelWidth
      height: hankoInner.implicitHeight + 44
      radius: 12
      color: lock.hankoScrim
      border.width: 2
      border.color: lock.toriiVermilion

      // Inner carved hanko double-border
      Rectangle {
        anchors.fill: parent
        anchors.margins: 7
        radius: 7
        color: "transparent"
        border.width: 1
        border.color: lock.withAlpha(lock.toriiVermilion, 0.55)
      }

      // Corner vermilion seal stamp emblem (平和) in top-right of wrapper
      Rectangle {
        anchors.top: parent.top
        anchors.right: parent.right
        anchors.topMargin: 14
        anchors.rightMargin: 14
        width: 34
        height: 34
        radius: 5
        color: lock.toriiVermilion

        Text {
          anchors.centerIn: parent
          text: "平和"
          textFormat: Text.PlainText
          color: lock.pureWashi
          font.family: lock.jpFont
          font.pixelSize: 12
          font.weight: Font.Bold
        }
      }

      Column {
        id: hankoInner
        anchors.centerIn: parent
        spacing: 6

        Text {
          anchors.horizontalCenter: parent.horizontalCenter
          text: "HEIWA  •  ZEN"
          textFormat: Text.PlainText
          color: lock.hinokiGold
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.88)
          font.letterSpacing: 3.6
        }

        Text {
          anchors.horizontalCenter: parent.horizontalCenter
          text: lock.clock("HH:mm")
          textFormat: Text.PlainText
          color: lock.pureWashi
          font.family: lock.serifFont
          font.pixelSize: Math.round(Style.font.baseSize * 6.8)
          font.weight: Font.Medium
          font.letterSpacing: 3
          layer.enabled: true
          layer.effect: MultiEffect {
            shadowEnabled: true
            shadowColor: lock.shadowInk
            shadowBlur: 0.9
            shadowVerticalOffset: 3
          }
        }

        // Fine Hinoki Gold hairline rule
        Rectangle {
          anchors.horizontalCenter: parent.horizontalCenter
          width: 140
          height: 1
          color: lock.withAlpha(lock.hinokiGold, 0.72)
        }

        Text {
          anchors.horizontalCenter: parent.horizontalCenter
          topPadding: 4
          text: lock.date("dddd").toUpperCase()
          textFormat: Text.PlainText
          color: lock.washiWhite
          font.family: lock.serifFont
          font.pixelSize: Math.round(Style.font.heading * 1.12)
          font.weight: Font.DemiBold
          font.letterSpacing: 3.2
        }

        Text {
          anchors.horizontalCenter: parent.horizontalCenter
          text: lock.date("d MMMM yyyy").toUpperCase()
          textFormat: Text.PlainText
          color: lock.lanternAmber
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 1.05)
          font.letterSpacing: 2.2
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          anchors.horizontalCenter: parent.horizontalCenter
          topPadding: 2
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.withAlpha(lock.washiWhite, 0.82)
          font.family: lock.monoFont
          font.pixelSize: Style.font.body
          font.letterSpacing: 1.2
        }
      }
    }

    // Minimal Hinoki Gold & Cedar password field aligned with the right panel
    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: lock.panelWidth
      height: 48
      radius: 10
      outlineThickness: 2
      showLockGlyph: true
      shakeOnFail: true
      textAlignment: TextInput.AlignLeft
      placeholder: lock.tr("Password")
      color: lock.cedarGlass
      textColor: lock.brightHinoki
      mutedColor: lock.slateMuted
      accentColor: lock.brightHinoki
      errorColor: lock.brightVermilion
      outlineColor: lock.activeInput ? lock.lanternAmber : lock.hinokiGold
      outlineErrorColor: lock.toriiVermilion
    }

    Binding {
      target: field.input
      property: "color"
      value: field.revealed ? lock.pureWashi : lock.lanternAmber
    }

    // User & keybind footer
    Text {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      text: lock.failedAttempts > 0
        ? lock.tr(lock.failedAttempts === 1 ? "1 failed attempt" : "%1 failed attempts").arg(lock.failedAttempts)
        : (lock.userName.toUpperCase() + "  •  Enter to unlock")
      textFormat: Text.PlainText
      color: lock.failedAttempts > 0 ? lock.brightVermilion : lock.withAlpha(lock.washiWhite, 0.68)
      font.family: lock.monoFont
      font.pixelSize: Style.font.bodySmall
      font.letterSpacing: 1.4
      layer.enabled: true
      layer.effect: MultiEffect {
        shadowEnabled: true
        shadowColor: lock.shadowInk
        shadowBlur: 0.85
        shadowVerticalOffset: 2
      }
    }
  }
}
