from Bio import SeqIO

input_file = "orchid.gbk.gbk"
output_file = "orchid_all_sequences.fasta"

records = list(SeqIO.parse(input_file, "genbank"))
with open(output_file, "w") as file:
    for record in records:
        file.write(f">{record.id}   {record.description}\n")
        file.write(str(record.seq) + "\n")

print(f" Conversion complete! {len(records)} sequences saved to {output_file}")

