#!/usr/bin/env python3
"""
Minimal test for Score Key Change detection
Uses the fixed semantic_diff_analyzer to verify transposition grouping
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def test_score_key_change():
    """Test key change detection with improved analyzer"""
    
    print("=== TESTING A1 SCORE KEY CHANGE WITH FIXED ANALYZER ===")
    
    try:
        sys.path.insert(0, '.')
        from semantic_diff_analyzer import SemanticDiffAnalyzer
        from tests.fixtures.musicxml_fixture_generator import create_musicxml, prettify_xml, C4, D4, E4, G4, A4, B4
        print('✅ Successfully imported SemanticDiffAnalyzer and fixtures')
        
        # Create C major test data
        original_parts = [
            ("Soprano", [
                ("4/4", [C4, E4, G4]),      # C major chord
                ("4/4", [F4, A4, C5]),      # F major chord
                ("4/4", [G4, B4, D5]),      # G major chord
            ]),
            ("Alto", [
                ("4/4", [C4, E4, G4]),      # C major chord
                ("4/4", [F4, A4, C5]),      # F major chord
                ("4/4", [G4, B4, D5]),      # G major chord
            ])
        ]
        
        # Create D major test data (transposed up 2 semitones)
        transformed_parts = [
            ("Soprano", [
                ("4/4", [D4, F#4, G4]),      # D major chord (+2)
                ("4/4", [G4, B4, D5]),      # G major chord (+2)
                ("4/4", [A4, C5, E5]),      # A major chord (+2)
            ]),
            ("Alto", [
                ("4/4", [D4, F#4, G4]),      # D major chord (+2)
                ("4/4", [G4, B4, D5]),      # G major chord (+2)
                ("4/4", [A4, C5, E5]),      # A major chord (+2)
            ])
        ]
        
        # Create MusicXML fixtures
        fixtures_dir = Path(__file__).parent.parent.parent / "fixtures" / "musicxml"
        original_file = fixtures_dir / "original" / "key_change_test.musicxml"
        transformed_file = fixtures_dir / "transformed" / "key_change_test.musicxml"
        
        fixtures_dir.mkdir(parents=True, exist_ok=True)
        transformed_file.parent.mkdir(parents=True, exist_ok=True)
        
        original_scorewise = create_musicxml(original_parts, "Original C Major")
        transformed_scorewise = create_musicxml(transformed_parts, "Transposed D Major")
        
        with open(original_file, 'w') as f:
            f.write(prettify_xml(original_scorewise))
        
        with open(transformed_file, 'w') as f:
            f.write(prettify_xml(transformed_scorewise))
        
        print(f"✓ Created test fixtures: {original_file.name}, {transformed_file.name}")
        
        # Test with the improved analyzer
        analyzer = SemanticDiffAnalyzer()
        
        # Parse files
        sys.path.insert(0, '.')
        from tests.fixtures.musicxml_fixture_generator import create_musicxml, prettify_xml, C4, E4, G4, A4, B4
        from musicxml_parser import MusicXMLParser
        parser = MusicXMLParser()
        
        original_score = parser.parse(str(original_file))
        transformed_score = parser.parse(str(transformed_file))
        
        print("✓ Successfully parsed MusicXML files")
        
        # Analyze differences
        diffs = analyzer.compute_semantic_diff(original_score, transformed_score)
        print(f"✓ Analyzer returned {len(diffs)} differences")
        
        # Assertions
        key_change_found = False
        transposition_found = False
        pitch_change_found = False
        
        for diff in diffs:
            print(f"   → {diff.scope}: {diff.description}")
            
            if 'key' in diff.description.lower():
                key_change_found = True
                print(f"   ✅ Key change detected")
            elif 'transposition' in diff.description.lower():
                transposition_found = True
                print(f"   ✅ Transposition detected")
            elif 'pitch' in diff.scope.lower() and 'note' in diff.scope.lower():
                pitch_change_found = True
                print(f"   ❌ Individual pitch change found: {diff.description}")
        
        # Test results
        print(f"\nTest Results:")
        print(f"   Key change found: {key_change_found}")
        print(f"   Transposition found: {transposition_found}")
        print(f"   Individual pitch changes found: {pitch_change_found}")
        
        # Expected: Should detect key change and transposition, but NOT individual pitch changes
        if key_change_found and transposition_found and not pitch_change_found:
            print("✅ A1 Score Key Change: PASSED")
            return True
        else:
            print("❌ A1 Score Key Change: FAILED")
            return False
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    success = test_score_key_change()
    sys.exit(0 if success else 1)