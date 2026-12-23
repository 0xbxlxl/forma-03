# Forma 03
## A single print with a linked lid

> **Unprinted prototype. Dry fit and motion only.** Keep it empty. No liquid, mouth contact, drinking, medication or dosing. Never replace any real closure, including a child-resistant cap. Use only a clean, empty test neck. Keep away from children. Do not use a bottle in service.

![The family](Collection.jpg)

Choose one nominal size and one neck. Browse the [5 mL](STL/5mL), [10 mL](STL/10mL) or [15 mL](STL/15mL) folder. Each STL is one continuous body, including a flexible web, a captive spring and a valve. No additional seals, fasteners, bottle print or assembly hardware. A **one-time spring preload** is necessary. A new print starts with its inlet open even though its lid is up.

**First experiment** — If your fixture has a 21.4 mm bore, try the 10 mL version first. Start by cutting a copy at Z = 9 mm in the slicer and keeping only the bottom as a disposable dry coupon. Test support removal, valve movement and ring capture there before attempting the entire part. Discard the coupon. It never attaches to the full print.

Open [Motion.html](Motion.html) in your extracted Kit folder. Choose **Both engaged** and scrub in both directions. The slider in the viewer controls time. Each physical part has one fixed volume.

## 1   Select a test neck

Use internal calipers at several angles at the mouth and again 5–6 mm down. Measure the smooth bore below any chamfer. Reject nonround, interrupted, heavily tapered or lined necks. A 28 mm thread designation does not identify this bore. Measure the largest outside diameter including threads across the first 6 mm too.

Choose the matching ID from 21, 21.4, 22, 23, 24, 25, 26 or 27 mm. Check the skirt ID in Geometry.csv. Allow at least 1 mm total clearance outside the threads as a starting allowance. The bore taper first meets an ideal cylinder at 5.5 mm insertion. Model probes clear at 5.3 mm and touch by 6 mm. This establishes neither grip nor leak resistance. At ID 21 the entry wall narrows to about 0.92 mm. Reject missing toolpaths or a loose fit. Do not scale the STL to change ID.

Reference dimensions in millimetres for ID 21.4. Closed height excludes any insertion into the fixture. The right column is a conservative calculated space above the overflow when inverted, after subtracting the stem and stopping at the plug tip.

|Nominal|Body Ø|Height closed|Print X × Y × Z|Pocket to crest|Upper space|
|---|---:|---:|---|---:|---:|
|5 mL|39.6|48.43|39.6 × 49.2 × 89.4|4.9998 mL|9.48 mL|
|10 mL|44.6|53.36|44.6 × 55.5 × 99.2|9.9998 mL|13.10 mL|
|15 mL|49.6|56.89|49.6 × 61.9 × 107.5|14.9997 mL|17.56 mL|

CAD precision is shown for audit. Delivered quantity is unknown. The press fit is removable and needs hand support. The shoulder lip cannot positively retain the bottle.

![Attachment and removal](Fit.jpg)

## 2   Slice the open part

Use the STL upright in millimetres, at 100%, with the spiral flat at Z = 0 and lid raised 106°. Start with well-calibrated 95A TPU as a material experiment. The same material must resist stem buckling yet flex in the latch and spider. Stiff PLA is unsuitable for the intended bends. Use the actual printer and filament profiles for thermal settings, extrusion and speeds. The slicer times below are generic comparisons.

- **Base checks.** PrusaSlicer 2.8.1, 0.4 mm nozzle, 0.20 mm first layer, 0.16 mm later layers, three walls, four bottom and top layers, 15% infill. No internal brim, no raft. Use a brim on the outside only if needed. The 24 baseline slices in Slicing.txt have supports off for comparison. They contain unsupported starts and should not be printed as sliced.
- **Lid supports.** Use support enforcers only. In model coordinates, the number faces −Y. Cover the raised lid with a 26 × 38 × 64 mm support enforcer centred at X = 0, Y = 22 and Z = deck + 40. For the three samples at ID 21.4, deck heights are 35.56, 40.49 and 44.02 mm respectively. Choose snug support, 0.24 mm top gap, 0.50 mm XY spacing, three interface layers and 1.7 mm pattern spacing. Allow removable supports on the external deck and bed. The support box must be a nonprinting modifier.
- **Checked with supports.** At ID 21.4, the 5, 10 and 15 mL toolpaths estimate 30.67, 37.24 and 43.89 g including supports, using density 1.21 g/cm³. Generic times run from 3 h 49 min to 5 h 12 min. All three showed support near the plug and long hook. In the 5 and 15, one fine outer grip ridge each lacks a support path within the 1 mm search at Z 85.40 and 103.48. Inspect and locally enforce or adjust the support interface at the ridges. Recheck the other IDs separately. The 10 mL example met that proximity screen at all flagged starts. Nearby support does not prove a printable bridge or easy removal.
- **Protect the mechanism.** Reject paths inside the pocket, under the valve, between the spring turns, across the inlet or inside the oval. The 10 mL side view below projects every support path onto a centre section. Support touching the plug, latch or web may weld to TPU. Remove it gently from the exposed sides with the body supported. Reject tears, fragments, rough lands and fused features. Do not cut into the mechanism.
- **Internal risks.** Inspect the first five layers for elephant foot and bridging across narrow gaps. The 0.80 mm spring with 0.94 mm wide arms, two 0.80 mm tether strips and 0.88 mm hinge are delicate. The upper seat projects inward 1.18 mm at Z 6.55 over a 0.90 mm axial gap. Sag can weld the valve closed. The rising chamber roof, inner catch ramps, web root and long unsupported stem also need inspection. There is no practical access for trapped supports. Reject an inaccessible defect.

![Support locations](Support.png)

## 3   Arm once, then inspect

![Spring and follower](Details.jpg)

1. Leave the lid open. Under magnification identify the hub, three spring arms, surrounding annular ring and four retaining ledges. Confirm two flexible straps join the ring to the body. They are internal tethers, never loose parts.
2. With the part off the neck use a blunt annular bench pusher, or equal pressure at opposing points on the **ring only**. A tool with roughly 13.0 mm outside diameter and 12.0 mm clear centre targets the ring while clearing the 13.28 mm constriction. Never press on the hub or the arms. Keep the tool parallel and stop at resistance. No tool remains attached.
3. The target is to move the ring base 2.40 mm inward past all four ramps. The resting OD 14.04 mm has to compress locally by 0.38 mm per side. All four ledges must capture it level. The model requires elastic interference during this step. If a ramp obstructs it, the ring twists, or a tether whitens, stop. Do not force it.
4. The centre should rise only 0.90 mm from the bottom datum until the disc meets the seat. The outer ring sits 1.50 mm above the hub base with the lid up and 2.80 mm above it when latched. Check for repeatable return, a centred stem and an unbroken web. If it will not arm or return, keep the print as a nonworking form model.

## 4   Check the linked motion dry

![Section sequence](Mechanism.jpg)

- Keep the part off the fixture so both ends remain visible. Release the hook by gently drawing it outwards. The study uses 1.45 mm tip movement. Lift slowly and watch the hub rise before the oval plug leaves the throat. Tilt the empty part and check the hub stays up at every angle. A sticky or loose valve is a failure.
- Return the lid with the hook clear. Check that the plug enters the oval before pushing the follower. Relax the hook under the front ledge. Reject any rim pinch, partial latch, bowed stem, ring shift or spring drag. Repeat ten times as an initial screen and inspect again after a rest. Record positions with a scale and side video. This does not establish a cycle life.
- On a matching empty fixture, hold the body, press straight on gently and verify that lid release does not unseat the attachment. Keep supporting both parts. Return upright and remove by the body with a straight pull. Never pull on the hinge, lift the fixture by the attachment or rely on friction while inverted.
- A full inspection of sealing contact requires instrumentation. Stop at these dry tests. Keep the part dry.

### Report a dry result

[Open a GitHub issue](https://github.com/0xbxlxl/forma-03/issues/new) with your STL filename, measured fixture bore, printer, nozzle, material, layer height and support settings. Mention whether the hook released cleanly, all four ledges held the ring and the hub returned before the plug cleared. Mark anything you could not observe as unknown. Include the first problem layer or a close-up if useful. Keep personal information out of public reports.

## 5   Interpret the study

The intended sequence starts with a latched lid. Its oval plug contacts a spherical follower, moving the orange stem down and opening an inlet with a 1.30 mm gap. During the proposed inversion, liquid would pass around the valve disc and up the same bore that displaced air must traverse in the opposite direction. Upright again, overflow would drain back over the raised central tube. Opening too early could trap excess.

When released, the spring is intended to close the valve before the oval interference land leaves the throat. For 5, 10 and 15 mL the model reaches its seat at 3.53°, 3.15° and 2.85°. First land exit occurs at 5.16°, 4.72° and 4.34°. Closing reverses that order. The nominal dwell of 1.50–1.64° allows very little tolerance. The plug deliberately overlaps its bore by about 0.06–0.16 mm radially when closed and locally up to 0.55 mm through engagement. Surface error, drag, bending and hysteresis could consume the entire margin.

There is **no separate vent** around the valve. The open rim is the intended route for both discharge and replacement air. The chamber may airlock or glug in either direction. A closed valve leaves a column above it with approximately 0.54, 0.68 or 0.75 mL of void. Residual liquid there, wetting and bubbles can change the amount released. The nominal pocket is the annulus between the 12.2 mm OD standpipe and the inner wall from floor to crest. The stem stays within the standpipe over this height. The upper-space calculation excludes the mouth above the plug tip.

The plug is displaced 5.6 mm toward the number. The raised oval is 17.2 × 14 mm outside with a 10.8 × 7.6 mm throat and 1.6 mm roundover. The fixed catch sits 7.88 mm below the leading crown. The plan clearance to the outside of the rim is 4.1, 6.6 and 9.1 mm respectively. The 5 mL size remains tight. These dimensions aim to leave room around the rim. They do not establish lip comfort. No human contact has been evaluated.

**Failure modes.** A failed seat, bowed stem, debris, an unarmed spring or open latch can permit continuing flow or bypass. Tipping, squeeze pressure, an accidental opening, a poor neck fit, print porosity, cracked seams and plug leakage can cause release outside the intended path. A wet valve may stick. The hook has only 0.70 mm of nominal radial capture. It may slip or creep. There is no interlock or child-resistant feature. The 4.8 mm web sees a nominal curvature radius of about 2.59 mm at 106° change, roughly 17% outer-fibre bending strain relative to its printed shape. Layer splitting and spring relaxation are plausible. A moulded PP hinge would need a separate material, tooling, release and fatigue design. The enclosed spider is especially difficult to mould.

No physical print, leak, pressure, sanitation, delivered-volume, compatibility, fatigue or user tests have been performed. A visible return to the seat cannot establish that the valve seals. Keep all trials dry.

## 6   Rebuild and audit

Work in a copy. Use Python 3.11 in an isolated environment. Keep the legend data with the source. Set IDS in forma.py to a measured bore in the 21–27 mm range, for example [22.6]. Keep all three volumes or set SIZES to [10]. Regeneration overwrites same-name files and reports. Other STLs remain in place.

    python3 -m pip install -r Source/requirements.txt
    python3 Source/forma.py
    python3 Source/verify.py
    python3 Source/motion.py
    python3 Source/clearance.py
    python3 Source/access.py

Checks.csv covers connectivity, orientation, winding, bounds, reloaded pocket subtraction, upper space and probe clearances. Travel.csv samples both directions, including 0.05° increments through the first 12°. Contact.csv records sampled rigid intersections and intended joints in mm³. Clearance.txt covers the latch sweep and retained column. Access.txt and Support.txt document layer starts and support paths. Motion, access and clearance studies use the 21.4 mm reference. The upper mechanism translates vertically with neck size. Reports describe calculations only.

To generate an optional **PrusaSlicer 2.8.1 only** project with the lid enforcer, run the command below from Kit with your local executable path. Use the printer profile appropriate to your machine. Set supports to enforcers only and apply the checked settings above. Verify the extra box is listed as a support enforcer. Never slice it as solid geometry. No printer instructions are distributed.

    python3 Source/support_project.py /path/to/prusa-slicer 10 21.4

Use the [project overview](https://github.com/0xbxlxl/forma-03) to find the film, Blender model and latest files.
