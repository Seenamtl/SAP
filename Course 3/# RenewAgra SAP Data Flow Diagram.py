# RenewAgra SAP Data Flow Diagram
# Output: RenewAgra_SAP_DataFlow_Diagram.png

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# Create the canvas
fig, ax = plt.subplots(figsize=(11, 7))

# --- Boxes (layers) ---

# Front-End Channels
ax.add_patch(Rectangle((0.5, 5.2), 3.5, 1.2, edgecolor='black', facecolor='#DCEEFF'))
ax.text(2.25, 5.8, "Front-End Channels\n(Customer Portal, Fiori Apps, Mobile, Web)",
        ha='center', va='center', fontsize=11, weight='bold')

# SAP BTP (Integration)
ax.add_patch(Rectangle((5.2, 3.8), 3.5, 1.2, edgecolor='black', facecolor='#DFF5D8'))
ax.text(6.95, 4.4, "SAP BTP\n(Integration Suite, APIs, Event Mesh)",
        ha='center', va='center', fontsize=11, weight='bold')

# SAP S/4HANA (Core ERP)
ax.add_patch(Rectangle((0.5, 2.3), 3.5, 1.2, edgecolor='black', facecolor='#FFF2CC'))
ax.text(2.25, 2.9, "SAP S/4HANA (Core ERP)\nFinance, SCM, Asset Mgmt",
        ha='center', va='center', fontsize=11, weight='bold')

# Analytics Layer
ax.add_patch(Rectangle((5.2, 0.9), 3.5, 1.2, edgecolor='black', facecolor='#FFD6E7'))
ax.text(6.95, 1.5, "Analytics Layer\nSAP Analytics Cloud / HANA Cloud",
        ha='center', va='center', fontsize=11, weight='bold')

# External Data Sources
ax.add_patch(Rectangle((9.2, 2.3), 2.0, 1.2, edgecolor='black', facecolor='#F0F0F0'))
ax.text(10.2, 2.9, "External Data\nIoT, Drones, Satellite",
        ha='center', va='center', fontsize=10)

# --- Flows (arrows) ---
arrow = dict(facecolor='black', arrowstyle='->', lw=2)

# Front-End ↔ BTP
ax.annotate('', xy=(5.2, 5.8), xytext=(4.0, 5.8), arrowprops=arrow)
ax.annotate('', xy=(4.0, 5.8), xytext=(5.2, 5.8), arrowprops=arrow)

# BTP ↔ S/4HANA
ax.annotate('', xy=(5.2, 4.4), xytext=(4.0, 3.5), arrowprops=arrow)
ax.annotate('', xy=(4.0, 3.5), xytext=(5.2, 4.4), arrowprops=arrow)

# BTP → Analytics
ax.annotate('', xy=(6.95, 3.8), xytext=(6.95, 2.3), arrowprops=arrow)

# External → BTP
ax.annotate('', xy=(9.2, 2.9), xytext=(8.7, 3.4), arrowprops=arrow)

# Users note
ax.text(0.5, 6.8, "CropCo / TransCrop / EnvoData users",
        ha='left', va='center', fontsize=10, style='italic')

# Finalize
ax.axis('off')
plt.tight_layout()
plt.savefig("RenewAgra_SAP_DataFlow_Diagram.png", dpi=300, bbox_inches='tight')
plt.close()
print("Saved: RenewAgra_SAP_DataFlow_Diagram.png")
