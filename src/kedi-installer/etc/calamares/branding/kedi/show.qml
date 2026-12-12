/* === This file is part of Calamares - <http://github.com/calamares> ===
 *
 *   Copyright 2015, Teo Mrnjavac <teo@kde.org>
 *
 *   Calamares is free software: you can redistribute it and/or modify
 *   it under the terms of the GNU General Public License as published by
 *   the Free Software Foundation, either version 3 of the License, or
 *   (at your option) any later version.
 *
 *   Calamares is distributed in the hope that it will be useful,
 *   but WITHOUT ANY WARRANTY; without even the implied warranty of
 *   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 *   GNU General Public License for more details.
 *
 *   You should have received a copy of the GNU General Public License
 *   along with Calamares. If not, see <http://www.gnu.org/licenses/>.
 */

import QtQuick 2.0;
import calamares.slideshow 1.0;

Presentation
{
    id: presentation

    Timer {
        interval: 10000
        running: true
        repeat: true
        onTriggered: presentation.goToNextSlide()
    }
    
    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Image {
            id: img1
            source: "slide-1-desktop.png"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 10
            fillMode: Image.PreserveAspectFit
            height: parent.height - 95
        }
        Text {
            color: "#202020"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: img1.bottom
            anchors.topMargin: 10
            text: "Welcome to Kedi GNU/Linux.<br/>"+
                  "Kedi GNU/Linux brings the OpenRC experience to Pisi Linux<br/>"+
                  "for a simple, reliable PID 1."
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Image {
            id: img2
            source: "slide-1-desktop.png"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 10
            fillMode: Image.PreserveAspectFit
            height: parent.height - 95
        }
        Text {
            color: "#202020"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: img2.bottom
            anchors.topMargin: 10
            text: "Kedi GNU/Linux'a hoş geldiniz.<br/>"+
                  "Kedi GNU/Linux, OpenRC'yi Pisi Linux'a getiriyor<br/>"+
                  "basit ve güvenilir bir PID 1 için"
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Image {
            id: img3
            source: "slide-2-menu.png"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 10
            fillMode: Image.PreserveAspectFit
            height: parent.height - 95
        }
        Text {
            color: "#202020"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: img3.bottom
            anchors.topMargin: 10
            text: "Everything in one menu.<br/>"+
                  "Press the Super key to open it."
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Image {
            id: img4
            source: "slide-2-menu.png"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 10
            fillMode: Image.PreserveAspectFit
            height: parent.height - 95
        }
        Text {
            color: "#202020"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: img4.bottom
            anchors.topMargin: 10
            text: "Her şey tek menüde.<br/>"+
                  "Açmak için Super tuşuna basın."
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Image {
            id: img5
            source: "slide-3-terminal.png"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 10
            fillMode: Image.PreserveAspectFit
            height: parent.height - 95
        }
        Text {
            color: "#202020"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: img5.bottom
            anchors.topMargin: 10
            text: "Services are plain shell scripts.<br/>"+
                  "Open them, read them, change them."
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Image {
            id: img6
            source: "slide-3-terminal.png"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 10
            fillMode: Image.PreserveAspectFit
            height: parent.height - 95
        }
        Text {
            color: "#202020"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: img6.bottom
            anchors.topMargin: 10
            text: "Servisler düz kabuk betikleridir.<br/>"+
                  "Açın, okuyun, değiştirin."
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Text {
            color: "#202020"
            anchors.centerIn: parent
            text: "Pisi's full package set.<br/>"+
                  "Over 6,500 packages, signed and mirrored by Kedi."
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Text {
            color: "#202020"
            anchors.centerIn: parent
            text: "Pisi'nin tüm paket havuzu.<br/>"+
                  "6.500'den fazla paket, Kedi tarafından imzalanmış ve yansıtılmış."
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Text {
            color: "#202020"
            anchors.centerIn: parent
            text: "Kedi is a young project, built in the open.<br/>"+
                  "Found a problem? Tell us on GitHub:<br/>"+
                  "github.com/kedilinux/kedilinux"
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }

    Slide {
        Rectangle { anchors.fill: parent; color: "#ffffff" }
        Text {
            color: "#202020"
            anchors.centerIn: parent
            text: "Kedi genç bir projedir ve açık geliştirilir.<br/>"+
                  "Bir sorun mu buldunuz? GitHub'da bildirin:<br/>"+
                  "github.com/kedilinux/kedilinux"
            wrapMode: Text.WordWrap
            width: 600
            horizontalAlignment: Text.Center
        }
    }
}
