from Bio import SeqIO
import csv
import matplotlib.pyplot as plt
import os


input_fasta = r"C:\Users\Win 11 Pro\PycharmProjects\PythonProject777\orchid_all_sequences.fasta"
output_csv = "orchid_analysis_summary.csv"
plots_folder = "orchid_plots"


os.makedirs(plots_folder, exist_ok=True)

with open(output_csv, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)


    writer.writerow(["Sequence_ID", "Length", "A", "T", "G", "C", "GC_percent"])


    for record in SeqIO.parse(input_fasta, "fasta"):
        seq = str(record.seq).upper()
        length = len(seq)

        A = seq.count("A")
        T = seq.count("T")
        G = seq.count("G")
        C = seq.count("C")

        GC = ((G + C) / length) * 100 if length > 0 else 0


        writer.writerow([record.id, length, A, T, G, C, f"{GC:.2f}"])

        plt.figure(figsize=(4, 3))
        plt.bar(["A", "T", "G", "C"], [A, T, G, C],
                color=["green", "blue", "red", "grey"],)
        plt.title(f"{record.id} (GC% = {GC:.2f})")
        plt.ylabel("Count")
        plt.tight_layout()

        plot_path = os.path.join(plots_folder, f"{record.id}_plot.png")
        plt.savefig(plot_path)
        plt.close()

print(" Analysis complete!")
print(f" CSV saved as: {output_csv}")
print(f" Plots saved in: {plots_folder}")


