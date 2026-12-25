# Third-party materials

The KiCad files store symbol and footprint data as part of the v1.1-dev design.
The project licenses cover the authors’ contributions. They do not grant
separate rights to upstream libraries, vendor drawings or trademarks.

- Standard KiCad library elements are subject to the [KiCad library license and design exception](https://www.kicad.org/libraries/license/).
- The original project used EasyEDA-derived component data, including the DP connector, relay and ESP module. See the [component notes](docs/build/lcsc-import.md) and [part identifiers](docs/parts/lcsc-selection.csv). Standalone local libraries and external 3D models are omitted pending redistribution review.
- Manufacturer datasheets and specifications linked in the documentation remain with their respective owners.

Use the saved schematic and board for inspection. Rebuild or obtain the relevant library entries before library updates. Missing local models affect 3D rendering.

## Duo USB-C footprint

[USB_C_HRO_Edge](duo/Duo.pretty/USB_C_HRO_Edge.kicad_mod) derives from
KiCad library contributors’ Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12.
Three front silkscreen lines were removed at the board edge. Pad geometry is unchanged.
[CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) with the [KiCad library exception](https://www.kicad.org/libraries/license/) applies.
