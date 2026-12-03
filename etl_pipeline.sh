#!/bin/bash

set -e

cd "$(dirname "$0")"

VCF="${1:-analysis-ready-snps.vcf}"

echo "Starting personal genomics ETL pipeline..."

# Step 1: Convert VCF to PLINK
echo "Converting VCF to PLINK..."

plink --vcf "$VCF" --allow-extra-chr --autosome --make-bed --out ancestry --threads 2 --memory 4000

# Step 2: Match reference SNPs and alleles
echo "Matching reference SNPs..."

awk 'NR==FNR {k=$1"_"$4; n[k]++; a[k]=$5; b[k]=$6; next} FNR==1 {print; next} n[$1]==1 && (($5==a[$1] && $6==b[$1]) || ($5==b[$1] && $6==a[$1]))' ancestry.bim refPanel_hg38.txt > refPanel_matched.txt

awk 'NR>1 {print $1}' refPanel_matched.txt > matched_snps.txt

plink --bfile ancestry --set-missing-var-ids @:# --make-bed --out ancestry_named --threads 2 --memory 4000

tr '_' ':' < matched_snps.txt > matched_snps_plink.txt

plink --bfile ancestry_named --extract matched_snps_plink.txt --make-bed --out ancestry_matched --threads 2 --memory 4000

# Step 3: Estimate ancestry
echo "Running FastNGSadmix..."

./fastNGSadmix/fastNGSadmix -plink ancestry_matched -Nname nInd_humanOrigins_7worldPops.txt -fname refPanel_matched.txt -whichPops all -out ancestry_results

# Step 4: Export ancestry CSV
echo "Generating ancestry CSV..."

awk 'BEGIN{OFS=","; print "Population,Country,Intensity"} NR==1{for(i=2;i<=NF;i++)p[i]=$i; next} NR==2{split("France,China,Russia,Brazil,Papua New Guinea,Pakistan,Nigeria",c,","); for(i=2;i<=NF;i++)print p[i],c[i-1],$i}' ancestry_results.qopt > ancestry.csv

# Step 5: Annotate traits
echo "Running traits annotation..."

python3 annotate_vcf.py "$VCF"

# Step 6: Export traits CSV
echo "Generating traits CSV..."

python3 -c "import sqlite3,csv; c=sqlite3.connect('personal_genomics.db'); cur=c.execute('SELECT rsID,chromosome,position,ref,alt,genotype,trait_name,effect,effect_size,source FROM results'); f=open('traits.csv','w',newline=''); w=csv.writer(f); w.writerow([d[0] for d in cur.description]); w.writerows(cur); f.close(); c.close()"

echo "ETL pipeline completed successfully!"
echo "Output files: ancestry.csv and traits.csv"
