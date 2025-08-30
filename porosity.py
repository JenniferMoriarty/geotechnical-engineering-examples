# Porosity from a boring log using Groundhog
# Log initials in comments: MC (moisture content), Gs (specific gravity), S (saturation), e (void ratio), n (porosity)

import groundhog.siteinvestigation.classification.phaserelations as gh

moisture_content_percent = 2.0   # MC from the log, e.g., "MC=15%"
specific_gravity = 2.65           # Gs; use 2.65 if not listed on the log
saturation = 1.0                  # S; we set 1.0 for a simple baseline (see note below)

water_content = moisture_content_percent / 100.0                
void_ratio = water_content * specific_gravity / saturation     

# Groundhog functions return a DICTIONARY with labeled values + units.
porosity = gh.porosity_voidratio(void_ratio) #just calculates a formula behind the scenes 

print("Void ratio (e) =", round(void_ratio, 3))
print("Porosity (n)   =", porosity)
