# Grilling round v01 : solar project plan

## Facts this round rests on

- The last 12 months (December 2025 to 11 December 2026) total about 10 900 kWh at the Enedis meter, of which about 2 300 kWh is the tenant's studio. November 2026, with the Ecodan heat pump, is 1 167 kWh (November 2025 : 1 305 kWh). The first 9 days of December 2026 average 58 kWh per day.
- A rough estimate of the cheapest configuration meeting the README minimums (9 modules of 455 Wc, Deye 6 kW inverter, Deye SE-F16 16 kWh battery) is about **10 600 €**, against a budget of 8 000 €. The battery (2 669 €, restocking announced) and the inverter (1 039 €) were read on wattuneed.com today. The other lines are August 2026 prices or estimates from the August quote : modules 945 €, mounting 710 €, DC and AC protections 1 090 €, cables 1 160 €, backup panel 400 €, Consuel 230 €, safety gear and material lift rental 400 €, annex insulation 800 €, safety items (source changeover switch, ventilation, extinguisher, smoke detector) 380 €, contingency 8 %.
- By scaling the August simulation, 4 kWc produces roughly 4 kWh per day in December. A 16 kWh battery cannot be filled by the panels in mid-winter.

## Q1 - Destination of the planning map

What should be true when the solar project planning is finished ?

- a) A decision-complete dossier : configuration, costed material list by supplier, regulatory path and installation order, ready for you to place orders
- b) Only the configuration (modules, battery, inverter, roof layout) ; quotes and paperwork are a later effort
- c) The planning also covers the execution, up to commissioning of the installation

➡️ Recommendation: a). The August work already covers most of the regulatory and installation ground, so the dossier is within reach, and execution is manual work that a planning map does not help with.

### Answer to Q1

Let's go with A.

## Q2 - Status of the August 2026 plan decisions

Do the August 2026 decisions stand where the new README requirements do not contradict them ? Those are :

1. CACSI (declared self-consumption without injection),
2. all modules on the SSE roof slope of building A,
3. landscape layout with 1762 x 1134 full-black modules,
4. current transformer on the owner's branch,
5. Base tariff,
6. no used 250 Wc modules.

- a) Yes, they stand ; only PV power, battery size, inverter size and budget are reopened
- b) No, everything is reopened

➡️ Recommendation: a). Those decisions rest on measurements and rules that the new requirements do not change.

### Answer to Q2

1. Approved
2. Look at the `@../conversations/2026-08-11-preparation-projet-solaire-electrique/photos-parcours-solaire` that I made from the app Sun Survezor from the SSE roof. Also, look at the `@../conversations/2026-08-11-preparation-projet-solaire-electrique/photos-des-pans`. I think we need 2 x 4 modules on WWS and NNE roof sides for a winter boost.
3. too early to say
4. I don't understand "current transformer on the owner's branch"
5. if during the winter time, the battery cannot be charged, we will use night charging (HC/HP tariff).
6. yes

## Q3 - What the 8 000 € budget covers

Which expenses count against the 8 000 € budget ?

- a) Everything : solar equipment, cables, protections, Consuel, safety gear, lift rental, annex insulation, contingency
- b) Everything except the annex insulation
- c) Only the solar equipment (modules, mounting, inverter, battery, protections, cables)

➡️ Recommendation: a), because it is the money that actually leaves your account. Note that even c) is about 7 600 € before contingency and leaves little margin.

### Answer to Q3

A. When I'll get the prices from wattuneed supplier, I'll know where I stand.

## Q4 - What gives way if the budget is exceeded

If the cheapest configuration meeting the README minimums still costs more than the 8 000 € budget, which of these gives way first ?

- a) The budget : go up to about 10 600 €
- b) The 16 kWh storage minimum : start with a smaller expandable battery (for example 10 kWh) and add later
- c) Some non-solar expenses : defer them (for example annex insulation or backup panel)
- d) Nothing yet : first get better prices from other suppliers, then decide

➡️ Recommendation: b). The August simulation showed almost no extra self-consumption beyond 10 kWh, and you asked for storage that can be expanded anyway. Winter battery temperature still makes the annex insulation hard to defer.

### Answer to Q4

## Q5 - Inverter power of 6 kVA

Is the 6 kVA Deye inverter a fixed choice, or a minimum ?

- a) Fixed : single-phase Deye 6 kW
- b) A minimum : the August choice of 8 kW (about 400 € more) stays possible

➡️ Recommendation: a). It suits 4 to 6 kWc and saves money. It does limit what can run during a power outage (see Q6).

### Answer to Q5

## Q6 - What the inverter must power during a grid outage

Which loads must the battery and inverter keep running during a grid outage ?

- a) Vital circuits only (living room, kitchen, lights, internet box, freezer), without the Ecodan heat pump
- b) Vital circuits plus the Ecodan heat pump
- c) The whole owner side of the house
- d) Nothing : backup is not needed

➡️ Recommendation: a). The heat pump draws about 3 to 4.5 kW at -7 °C, which uses up most of a 6 kW inverter and empties 16 kWh in a few hours.

### Answer to Q6

## Q7 - Charging the battery from the grid

May the inverter charge the battery from the grid ?

- a) Yes, allowed (for example before a forecast outage, or if off-peak tariffs become worthwhile)
- b) No, solar charging only

➡️ Recommendation: a). It is legal under CACSI and costs nothing to keep available. It should not drive the sizing, since you are on the Base tariff.

### Answer to Q7

## Q8 - Meaning of "injection is forbidden"

Is "no injection into the grid" satisfied by a CACSI declaration to Enedis, with the inverter limiting its output so nothing flows back ?

- a) Yes
- b) No, I mean something else (describe it)

➡️ Recommendation: a). Any production installation connected to the grid must be declared, even with zero injection.

### Answer to Q8

## Q9 - The tenant's studio

Should the tenant's studio stay supplied by the grid only ?

- a) Yes, solar and battery serve the owner side only
- b) No, surplus solar may supply the studio

➡️ Recommendation: a), as decided in August. Changing it raises questions about reselling electricity to the tenant.

### Answer to Q9

## Q10 - PV power to install

The README says at least 4 kWc of modules ; the August plan chose 6 kWc. Which PV power should the plan aim for ?

- a) About 4 kWc only
- b) As much as the budget allows, up to 6 kWc
- c) About 4 kWc now, with rails, strings and inverter chosen so modules can be added up to 6 kWc later

➡️ Recommendation: c). It respects the budget now. Adding modules later means a second visit to the roof, so b) wins if you would rather climb only once.

### Answer to Q10

## Q11 - Target installation date

When do you want the solar installation to be in service ?

- a) Spring 2027
- b) Summer or autumn 2027
- c) As soon as possible, this winter

➡️ Recommendation: a). It leaves time for the town hall declaration and supplier stock, and captures a full sunny season.

### Answer to Q11

## Q12 - How storage should expand

How should storage be added later without changing the system ?

- a) By adding identical Deye packs in parallel to the first one, whatever their size
- b) In small steps of about 5 kWh
- c) No preference : the cheapest route

➡️ Recommendation: c), limited to Deye-compatible low-voltage batteries, so that the answer to Q4 decides the first pack size.

### Answer to Q12
