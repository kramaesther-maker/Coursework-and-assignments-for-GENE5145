import sqlite3
import sys

# Check that a VCF file was provided
if len(sys.argv) != 2:
    print("Usage: python annotate_vcf.py <vcf_file>")
    sys.exit(1)

vcf_file = sys.argv[1]

# Connect to the personal genomics database
conn = sqlite3.connect("personal_genomics.db")
cursor = conn.cursor()


# Create a table to store VCF annotation results
cursor.execute("""
CREATE TABLE IF NOT EXISTS results (
    result_id INTEGER PRIMARY KEY,
    rsID TEXT,
    chromosome TEXT,
    position INTEGER,
    ref TEXT,
    alt TEXT,
    genotype TEXT,
    trait_name TEXT,
    effect TEXT,
    effect_size REAL,
    source TEXT
)
""")

# Clear previous results before processing a new VCF
cursor.execute("DELETE FROM results")

# Read the VCF file and find matching SNPs
with open(vcf_file, "r") as vcf:
    for line in vcf:
        # Skip header lines
        if line.startswith("#"):
            continue

        fields = line.strip().split("\t")

        chromosome = fields[0]
        position = int(fields[1])
        rsid = fields[2]
        ref = fields[3]
        alt = fields[4]

        # Extract the sample genotype
        genotype = fields[9].split(":")[0] if len(fields) > 9 else "NA"

        # Query the database for matching SNP associations
        cursor.execute("""
            SELECT SNPs.rsID,
                   Traits.trait_name,
                   SNP_Associations.effect,
                   SNP_Associations.effect_size,
                   SNP_Associations.source
            FROM SNPs
            JOIN SNP_Associations
                ON SNPs.snp_id = SNP_Associations.snp_id
            JOIN Traits
                ON SNP_Associations.trait_id = Traits.trait_id
            WHERE SNPs.chromosome = ?
              AND SNPs.position = ?
              AND SNPs.ref = ?
              AND SNPs.alt = ?
        """, (chromosome, position, ref, alt)) 
        matches = cursor.fetchall()

        # Save each matching SNP-trait association
        for rsid, trait_name, effect, effect_size, source in matches: 
            cursor.execute("""
                INSERT INTO results (
                    rsID, chromosome, position, ref, alt,
                    genotype, trait_name, effect, effect_size, source
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                rsid, chromosome, position, ref, alt,
                genotype, trait_name, effect, effect_size, source
            ))

# Save all results to the SQLite database
conn.commit()

# Count the saved annotations
cursor.execute("SELECT COUNT(*) FROM results")
total = cursor.fetchone()[0]

print(f"Annotation complete! {total} matching associations saved to the results table.")

# Close the database connection
conn.close()
