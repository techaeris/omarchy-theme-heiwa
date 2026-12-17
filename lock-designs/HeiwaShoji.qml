// HEIWA (平和) Centered Washi Shoji Pane lockscreen design for Omarchy Lockscreen Explorer.
// Features a soft textured washi Shoji lattice pane with vertical Japanese calligraphy (平和),
// centered serif clock, date, and live weather readout.
// Edit here or with:
//   omarchy-shell lock editDesign my-heiwashoji
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 18

  // HEIWA Japanese Serenity palette
  readonly property color midnightInk: "#12131a"
  readonly property color shojiPane: Qt.rgba(25 / 255, 24 / 255, 29 / 255, 0.80)
  readonly property color shojiInput: Qt.rgba(18 / 255, 19 / 255, 26 / 255, 0.88)
  readonly property color shadowInk: Qt.rgba(8 / 255, 8 / 255, 12 / 255, 0.92)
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

  // 1. Active HEIWA wallpaper with warm tranquil vignette
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.14
    dim: 0.18
    contrast: 0.0
    vignette: true
    vignetteTop: 0.18
    vignetteMiddle: 0.04
    vignetteBottom: 0.24
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Textured Washi Shoji Pane
  Rectangle {
    id: shojiCard
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(36, Math.min(72, lock.height * 0.058)))
    width: Math.max(clockRow.implicitWidth + 116, 460)
    height: clockRow.implicitHeight + 68
    radius: 10
    color: lock.shojiPane
    border.width: 1
    border.color: lock.withAlpha(lock.hinokiGold, 0.42)
    clip: true

    // Subtle internal Shoji wooden lattice (kumiko muntins) & washi paper sheen
    Rectangle {
      anchors.fill: parent
      anchors.margins: 7
      radius: 6
      color: Qt.rgba(237 / 255, 232 / 255, 223 / 255, 0.03)
      border.width: 1
      border.color: lock.withAlpha(lock.cedarBark, 0.34)
    }

    // Fine Shoji horizontal wood rail accents
    Rectangle {
      anchors.top: parent.top
      anchors.horizontalCenter: parent.horizontalCenter
      anchors.topMargin: 0
      width: 112
      height: 2
      color: lock.lanternAmber
    }
    Rectangle {
      anchors.bottom: parent.bottom
      anchors.horizontalCenter: parent.horizontalCenter
      anchors.bottomMargin: 0
      width: 112
      height: 2
      color: lock.withAlpha(lock.hinokiGold, 0.65)
    }

    // Subtle vertical Shoji lattice ribs
    Rectangle {
      x: 24; y: 14; width: 1; height: parent.height - 28
      color: lock.withAlpha(lock.cedarBark, 0.22)
    }
    Rectangle {
      x: parent.width - 25; y: 14; width: 1; height: parent.height - 28
      color: lock.withAlpha(lock.cedarBark, 0.22)
    }

    Row {
      id: clockRow
      anchors.centerIn: parent
      spacing: 30

      // Vertical Japanese Calligraphy Column ("平和") + Vermilion Hanko pip
      Column {
        anchors.verticalCenter: parent.verticalCenter
        spacing: 6

        Text {
          anchors.horizontalCenter: parent.horizontalCenter
          text: "平\n和"
          textFormat: Text.PlainText
          color: lock.withAlpha(lock.washiWhite, 0.90)
          font.family: lock.jpFont
          font.pixelSize: Math.round(Style.font.baseSize * 2.75)
          font.weight: Font.Bold
          lineHeight: 1.05
          horizontalAlignment: Text.AlignHCenter
          layer.enabled: true
          layer.effect: MultiEffect {
            shadowEnabled: true
            shadowColor: lock.shadowInk
            shadowBlur: 0.75
            shadowVerticalOffset: 2
          }
        }

        // Miniature Vermilion Hanko signature stamp
        Rectangle {
          anchors.horizontalCenter: parent.horizontalCenter
          width: 24
          height: 24
          radius: 4
          color: lock.toriiVermilion
          border.width: 1
          border.color: lock.withAlpha(lock.pureWashi, 0.45)

          Text {
            anchors.centerIn: parent
            text: "印"
            textFormat: Text.PlainText
            color: lock.pureWashi
            font.family: lock.jpFont
            font.pixelSize: 12
            font.weight: Font.Bold
          }
        }
      }

      // Shoji vertical mullion separator
      Rectangle {
        width: 1
        height: mainCol.implicitHeight - 8
        anchors.verticalCenter: parent.verticalCenter
        color: lock.withAlpha(lock.hinokiGold, 0.36)
      }

      // Main Centered Clock, Date & Weather stack
      Column {
        id: mainCol
        anchors.verticalCenter: parent.verticalCenter
        spacing: 6

        Text {
          anchors.horizontalCenter: parent.horizontalCenter
          text: "HEIWA  //  JAPANESE SERENITY"
          textFormat: Text.PlainText
          color: lock.withAlpha(lock.hinokiGold, 0.85)
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.88)
          font.letterSpacing: 3.4
        }

        Text {
          anchors.horizontalCenter: parent.horizontalCenter
          text: lock.clock("HH:mm")
          textFormat: Text.PlainText
          color: lock.pureWashi
          font.family: lock.serifFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.8)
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

        Text {
          anchors.horizontalCenter: parent.horizontalCenter
          text: (lock.date("dddd") + "  •  " + lock.date("MMMM d")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.lanternAmber
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 1.25)
          font.weight: Font.DemiBold
          font.letterSpacing: 3.6
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          anchors.horizontalCenter: parent.horizontalCenter
          topPadding: 2
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.withAlpha(lock.washiWhite, 0.88)
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 1.15)
          font.letterSpacing: 1.4
        }
      }
    }
  }

  // 3. Centered Andon Lantern Amber password field & user signature
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.14)
    spacing: 16

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 344
      height: 52
      radius: 12
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("Enter passphrase")
      color: lock.shojiInput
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

    Text {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      text: "平和  " + lock.userName.toUpperCase() + "  •  HEIWA"
      textFormat: Text.PlainText
      color: lock.hinokiGold
      font.family: lock.monoFont
      font.pixelSize: Math.round(Style.font.baseSize * 1.08)
      font.weight: Font.DemiBold
      font.letterSpacing: 3.6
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
