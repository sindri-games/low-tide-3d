"""Static contracts complement tests/play.sh, which plays the actual game."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCENE = json.loads((ROOT / 'low-tide.scene').read_text())
ENTITIES = {e['id']: e for e in SCENE['entities']}


class HomeTests(unittest.TestCase):
    def test_parentage(self):
        self.assertEqual(len(ENTITIES), len(SCENE['entities']))
        for part in ('crew', 'cabin', 'wheel', 'gangway', 'stove', 'vine', 'bunk'):
            self.assertEqual(ENTITIES[part]['parent'], 'deck')
        self.assertEqual(ENTITIES['deck']['parent'], 'crawler')

    def test_floor_plan(self):
        deck = ENTITIES['deck']['components']['sindri.tilemap']
        def tile(x, y):
            return deck['tiles'][deck['columns'] * y + x]
        self.assertEqual((deck['columns'], deck['rows']), (11, 18))
        self.assertEqual((tile(5,4), tile(4,6), tile(8,7)), (5, 21, 10))
        for y in (8,10):
            for x in (4,6):
                self.assertEqual(tile(x,y), 0)

    def test_frames(self):
        for sheet in (ROOT / 'textures').rglob('*.sheet'):
            self.assertTrue(sheet.with_suffix('.png').is_file())
            for x,y,w,h in json.loads(sheet.read_text()).get('sprites', {}).values():
                self.assertGreater(min(w,h), 0)
                self.assertGreaterEqual(min(x,y), 0)
                self.assertLessEqual(max(x+w,y+h), 1.00001)

    def test_hold_extensions(self):
        for i in range(3):
            for kind, y in [('bay', 12), ('bumper', 13.5)]:
                part = ENTITIES[kind + str(i)]
                self.assertEqual(part['parent'], 'deck')
                self.assertTrue(part['disabled'])
                self.assertEqual(part['transform_3d']['position'][1], -y - 2*i)
                self.assertLess(part['components']['sindri.sprite']['layer'],
                                ENTITIES['deck']['components']['sindri.tilemap']['layer'])
