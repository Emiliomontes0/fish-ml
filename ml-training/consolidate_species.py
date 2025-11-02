"""
Consolidate duplicate species names in the dataset.
Merges scientific and common names that refer to the same fish.
"""

import os
import shutil

# Mapping of species to consolidate
consolidation_map = {
    # Scientific name -> Common name to keep
    'carangidae_-jacks-': 'jack',
    'lutjanidae_-snappers-': 'snapper',
    'serranidae_-groupers-': 'grouper',
    'scombridae_-tunas-': 'tuna',
    'acanthuridae_-surgeonfishes-': 'surgeon',
    'scaridae_-parrotfishes-': 'parrot',
    'shark_-selachimorpha-': 'shark',
    'pomacanthidae_-angelfishes-': 'angel',
    'pomacentridae_-damselfishes-': 'damsel',
    'labridae_-wrasse-': 'wrasse',
    'zanclidae_-moorish_idol-': 'angel',  # Moorish idol is a type of angelfish
    'zanclidae_(moorish_idol)': 'angel',
    'balistidae_-triggerfishes-': 'trigger',
    'ephippidae_-spadefishes-': 'spade'
}

def consolidate_species(source_dir='data/raw'):
    """Consolidate duplicate species into single folders."""
    print("\n" + "=" * 70)
    print("  Consolidating Duplicate Species")
    print("=" * 70 + "\n")
    
    if not os.path.exists(source_dir):
        print(f"❌ Error: Directory not found: {source_dir}")
        return False
    
    moved_count = 0
    for scientific_name, common_name in consolidation_map.items():
        scientific_path = os.path.join(source_dir, scientific_name)
        common_path = os.path.join(source_dir, common_name)
        
        if os.path.exists(scientific_path):
            # Move or merge with common name folder
            if os.path.exists(common_path):
                print(f"📦 Merging {scientific_name} -> {common_name}")
                # Move files from scientific to common
                for file in os.listdir(scientific_path):
                    src = os.path.join(scientific_path, file)
                    dst = os.path.join(common_path, file)
                    if not os.path.exists(dst):
                        shutil.move(src, dst)
                    moved_count += 1
                # Remove empty scientific folder
                os.rmdir(scientific_path)
            else:
                print(f"📦 Renaming {scientific_name} -> {common_name}")
                os.rename(scientific_path, common_path)
    
    print(f"\n✅ Consolidated {moved_count} images")
    print("\nNew species list:")
    species = [d for d in os.listdir(source_dir) if os.path.isdir(os.path.join(source_dir, d))]
    for s in sorted(species):
        count = len(os.listdir(os.path.join(source_dir, s)))
        print(f"  - {s}: {count} images")
    
    return True

def main():
    consolidate_species('data/raw')
    print("\n" + "=" * 70)
    print("Consolidation complete! Now run: python prepare_data.py")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    main()

