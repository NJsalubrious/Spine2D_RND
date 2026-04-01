"""
rig_generator.py — Example Spine JSON skeleton generator.

This script demonstrates the PyCharm-to-Spine Live Update pipeline.
When saved, PyCharm's File Watcher triggers spine_bridge.bat, which:
  1. Runs this script → outputs generated_data.json
  2. Invokes Spine CLI → imports JSON into main_character.spine

Customize the skeleton data below to match your rig requirements.
The output conforms to the Spine JSON specification:
  - skeleton: metadata (version, AABB, image paths)
  - bones: hierarchical joint chain with parent references
  - slots: draw-order array (back-to-front) binding attachments to bones
  - skins: named collections mapping slot → placeholder → attachment

Usage:
    python rig_generator.py                        # outputs generated_data.json
    python rig_generator.py --output my_rig.json   # custom output path
"""

import json
import os
import sys
import argparse
from datetime import datetime


def build_skeleton_data():
    """
    Constructs a complete Spine JSON skeleton dictionary.

    Returns a dict ready for json.dump() containing:
      - skeleton metadata (version, dimensions, image paths)
      - bones array with parent-child hierarchy
      - slots array defining back-to-front draw order
      - skins with default region attachments

    Modify this function to procedurally generate your own rig.
    """
    skeleton_data = {
        # ── Skeleton Metadata ─────────────────────────────────────────
        # The root container: hash, Spine version, AABB origin/size,
        # and local directory routing for images and audio.
        "skeleton": {
            "hash": "",
            "spine": "4.2",
            "x": -100,
            "y": 0,
            "width": 200,
            "height": 400,
            "images": "./images/",
            "audio": "./audio/"
        },

        # ── Bone Hierarchy ────────────────────────────────────────────
        # The 2D equivalent of Maya's joint DAG.
        # Each bone defines: parent (string ref), length, transform mode,
        # and local-space x, y, rotation, scaleX, scaleY.
        "bones": [
            {
                "name": "root"
            },
            {
                "name": "hip",
                "parent": "root",
                "length": 40,
                "x": 0,
                "y": 120
            },
            {
                "name": "torso",
                "parent": "hip",
                "length": 80,
                "x": 0,
                "y": 0
            },
            {
                "name": "head",
                "parent": "torso",
                "length": 50,
                "x": 0,
                "y": 80
            },
            {
                "name": "upper-arm-L",
                "parent": "torso",
                "length": 60,
                "x": -20,
                "y": 60,
                "rotation": -90
            },
            {
                "name": "lower-arm-L",
                "parent": "upper-arm-L",
                "length": 55,
                "x": 60,
                "y": 0
            },
            {
                "name": "upper-arm-R",
                "parent": "torso",
                "length": 60,
                "x": 20,
                "y": 60,
                "rotation": 90
            },
            {
                "name": "lower-arm-R",
                "parent": "upper-arm-R",
                "length": 55,
                "x": 60,
                "y": 0
            },
            {
                "name": "upper-leg-L",
                "parent": "hip",
                "length": 70,
                "x": -15,
                "y": 0,
                "rotation": -90
            },
            {
                "name": "lower-leg-L",
                "parent": "upper-leg-L",
                "length": 65,
                "x": 70,
                "y": 0
            },
            {
                "name": "upper-leg-R",
                "parent": "hip",
                "length": 70,
                "x": 15,
                "y": 0,
                "rotation": 90
            },
            {
                "name": "lower-leg-R",
                "parent": "upper-leg-R",
                "length": 65,
                "x": 70,
                "y": 0
            }
        ],

        # ── Slots (Draw Order) ────────────────────────────────────────
        # Strict back-to-front rendering order.
        # First element = furthest background, last = frontmost.
        # Decouples the bone transform hierarchy from visual rendering.
        "slots": [
            {"name": "slot-upper-leg-R", "bone": "upper-leg-R", "attachment": "upper-leg-R"},
            {"name": "slot-lower-leg-R", "bone": "lower-leg-R", "attachment": "lower-leg-R"},
            {"name": "slot-upper-leg-L", "bone": "upper-leg-L", "attachment": "upper-leg-L"},
            {"name": "slot-lower-leg-L", "bone": "lower-leg-L", "attachment": "lower-leg-L"},
            {"name": "slot-upper-arm-R", "bone": "upper-arm-R", "attachment": "upper-arm-R"},
            {"name": "slot-lower-arm-R", "bone": "lower-arm-R", "attachment": "lower-arm-R"},
            {"name": "slot-hip",         "bone": "hip",         "attachment": "hip"},
            {"name": "slot-torso",       "bone": "torso",       "attachment": "torso"},
            {"name": "slot-head",        "bone": "head",        "attachment": "head"},
            {"name": "slot-upper-arm-L", "bone": "upper-arm-L", "attachment": "upper-arm-L"},
            {"name": "slot-lower-arm-L", "bone": "lower-arm-L", "attachment": "lower-arm-L"}
        ],

        # ── Skins ─────────────────────────────────────────────────────
        # Named collections mapping slot → placeholder → attachment.
        # The "default" skin provides the base setup-pose attachments.
        # Additional skins can be stacked at runtime via SetSkin().
        "skins": [
            {
                "name": "default",
                "attachments": {
                    "slot-hip":         {"hip":         {"type": "region", "width": 50,  "height": 40}},
                    "slot-torso":       {"torso":       {"type": "region", "width": 60,  "height": 80}},
                    "slot-head":        {"head":        {"type": "region", "width": 55,  "height": 55}},
                    "slot-upper-arm-L": {"upper-arm-L": {"type": "region", "width": 60,  "height": 20}},
                    "slot-lower-arm-L": {"lower-arm-L": {"type": "region", "width": 55,  "height": 18}},
                    "slot-upper-arm-R": {"upper-arm-R": {"type": "region", "width": 60,  "height": 20}},
                    "slot-lower-arm-R": {"lower-arm-R": {"type": "region", "width": 55,  "height": 18}},
                    "slot-upper-leg-L": {"upper-leg-L": {"type": "region", "width": 70,  "height": 25}},
                    "slot-lower-leg-L": {"lower-leg-L": {"type": "region", "width": 65,  "height": 22}},
                    "slot-upper-leg-R": {"upper-leg-R": {"type": "region", "width": 70,  "height": 25}},
                    "slot-lower-leg-R": {"lower-leg-R": {"type": "region", "width": 65,  "height": 22}}
                }
            }
        ],

        # ── Animations ────────────────────────────────────────────────
        # Empty placeholder — add bone/slot/event timelines here.
        "animations": {}
    }
    return skeleton_data


def main():
    parser = argparse.ArgumentParser(
        description="Generate a Spine JSON skeleton file for the Live Update pipeline."
    )
    parser.add_argument(
        "--output", "-o",
        default="generated_data.json",
        help="Output JSON file path (default: generated_data.json)"
    )
    args = parser.parse_args()

    output_path = args.output
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"[rig_generator] {timestamp} — Building skeleton data...")
    skeleton_data = build_skeleton_data()

    print(f"[rig_generator] Writing to: {os.path.abspath(output_path)}")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(skeleton_data, f, indent=2)

    print(f"[rig_generator] {timestamp} — Success. {os.path.getsize(output_path)} bytes written.")


if __name__ == "__main__":
    main()
