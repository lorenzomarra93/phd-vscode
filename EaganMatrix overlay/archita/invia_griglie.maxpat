{
 "patcher": {
  "fileversion": 1,
  "appversion": {
   "major": 9,
   "minor": 0,
   "revision": 0,
   "architecture": "x64",
   "modernui": 1
  },
  "classnamespace": "box",
  "rect": [
   80,
   80,
   560,
   220
  ],
  "openinpresentation": 1,
  "boxes": [
   {
    "box": {
     "id": "c1",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      10,
      520,
      20
     ],
     "text": "Archita enarmonico: manda le griglie 80 e 81 al ContinuuMini (chiudi prima l'Haken Editor)",
     "presentation": 1,
     "presentation_rect": [
      10,
      8,
      520,
      20
     ],
     "fontsize": 13.0
    }
   },
   {
    "box": {
     "id": "c2",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      40,
      300,
      18
     ],
     "text": "1. scegli la porta del ContinuuMini",
     "presentation": 1,
     "presentation_rect": [
      10,
      36,
      300,
      18
     ]
    }
   },
   {
    "box": {
     "id": "lb",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      20,
      70,
      60,
      22
     ],
     "outlettype": [
      "bang"
     ],
     "text": "loadbang"
    }
   },
   {
    "box": {
     "id": "mi",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 2,
     "patching_rect": [
      20,
      100,
      70,
      22
     ],
     "outlettype": [
      "",
      ""
     ],
     "text": "midiinfo"
    }
   },
   {
    "box": {
     "id": "um",
     "maxclass": "umenu",
     "numinlets": 1,
     "numoutlets": 3,
     "patching_rect": [
      20,
      130,
      240,
      22
     ],
     "outlettype": [
      "int",
      "",
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      58,
      260,
      22
     ]
    }
   },
   {
    "box": {
     "id": "c3",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      170,
      300,
      18
     ],
     "text": "2. premi per inviare (circa un secondo)",
     "presentation": 1,
     "presentation_rect": [
      10,
      90,
      300,
      18
     ]
    }
   },
   {
    "box": {
     "id": "bt",
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      20,
      200,
      30,
      30
     ],
     "outlettype": [
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      112,
      30,
      30
     ]
    }
   },
   {
    "box": {
     "id": "tb",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      20,
      240,
      50,
      22
     ],
     "outlettype": [
      "bang",
      "bang"
     ],
     "text": "t b b"
    }
   },
   {
    "box": {
     "id": "rd",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      80,
      270,
      170,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "read griglie_archita.mid"
    }
   },
   {
    "box": {
     "id": "st",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      270,
      40,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "start"
    }
   },
   {
    "box": {
     "id": "sq",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      20,
      310,
      50,
      22
     ],
     "outlettype": [
      "int",
      "bang"
     ],
     "text": "seq"
    }
   },
   {
    "box": {
     "id": "mo",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      350,
      60,
      22
     ],
     "outlettype": [],
     "text": "midiout"
    }
   },
   {
    "box": {
     "id": "ok",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      100,
      350,
      200,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "",
     "presentation": 1,
     "presentation_rect": [
      50,
      116,
      260,
      22
     ]
    }
   },
   {
    "box": {
     "id": "fatto",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      100,
      310,
      150,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "set inviato: 2 griglie"
    }
   },
   {
    "box": {
     "id": "c4",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      390,
      520,
      50
     ],
     "text": "3. apri l'Haken Editor, carica 'Archita Enarmonico Tri.mid', controlla Tuning = Custom Grid b0 e Round Rate 127, salva in un user preset",
     "presentation": 1,
     "presentation_rect": [
      10,
      150,
      520,
      36
     ]
    }
   }
  ],
  "lines": [
   {
    "patchline": {
     "source": [
      "lb",
      0
     ],
     "destination": [
      "mi",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "mi",
      0
     ],
     "destination": [
      "um",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "um",
      1
     ],
     "destination": [
      "mo",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "bt",
      0
     ],
     "destination": [
      "tb",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "tb",
      1
     ],
     "destination": [
      "rd",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "tb",
      0
     ],
     "destination": [
      "st",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "rd",
      0
     ],
     "destination": [
      "sq",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "st",
      0
     ],
     "destination": [
      "sq",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "sq",
      0
     ],
     "destination": [
      "mo",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "sq",
      1
     ],
     "destination": [
      "fatto",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "fatto",
      0
     ],
     "destination": [
      "ok",
      0
     ]
    }
   }
  ]
 }
}