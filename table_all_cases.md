# All test cases

Energies in hartree, forces in hartree/bohr. GEO_OPT and MD: first distance (X-H or O-O) of every group in Angstrom, the requested one in brackets.

- current CP2K master: right in 32 of 172 runs (ENERGY_FORCE 8 of 42, DEBUG 8 of 42, GEO_OPT 8 of 38, MD 8 of 50)
- pull request: right in 172 of 172 runs (ENERGY_FORCE 42 of 42, DEBUG 42 of 42, GEO_OPT 38 of 38, MD 50 of 50)

| case | order of the sections | run type | MPI ranks | current CP2K master | pull request |
|---|---|---|---|---|---|
| two_water_molecules | sections in order | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| two_water_molecules | sections in order | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| two_water_molecules | sections in order | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000003 |
| two_water_molecules | sections in order | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000003 |
| two_water_molecules | sections in order | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06) |
| two_water_molecules | sections in order | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06) |
| two_water_molecules | sections in order | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06) |
| two_water_molecules | sections in order | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06) |
| two_water_molecules | sections exchanged | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| two_water_molecules | sections exchanged | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| two_water_molecules | sections exchanged | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000003 |
| two_water_molecules | sections exchanged | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000003 |
| two_water_molecules | sections exchanged | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06) |
| two_water_molecules | sections exchanged | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06) |
| two_water_molecules | sections exchanged | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06) |
| two_water_molecules | sections exchanged | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06) |
| two_ammonia_molecules | sections in order | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 1.007040 (reference 1.007040), largest force error 0.000000 |
| two_ammonia_molecules | sections in order | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 1.007040 (reference 1.007040), largest force error 0.000000 |
| two_ammonia_molecules | sections in order | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000007 |
| two_ammonia_molecules | sections in order | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000007 |
| two_ammonia_molecules | sections in order | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 1.001 (1.00); 1.099 (1.10) |
| two_ammonia_molecules | sections in order | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 1.001 (1.00); 1.099 (1.10) |
| two_ammonia_molecules | sections in order | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 1.001 (1.00); 1.099 (1.10) |
| two_ammonia_molecules | sections in order | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 1.001 (1.00); 1.099 (1.10) |
| two_ammonia_molecules | sections exchanged | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 1.007040 (reference 1.007040), largest force error 0.000000 |
| two_ammonia_molecules | sections exchanged | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 1.007040 (reference 1.007040), largest force error 0.000000 |
| two_ammonia_molecules | sections exchanged | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000007 |
| two_ammonia_molecules | sections exchanged | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000007 |
| two_ammonia_molecules | sections exchanged | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 1.001 (1.00); 1.099 (1.10) |
| two_ammonia_molecules | sections exchanged | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 1.001 (1.00); 1.099 (1.10) |
| two_ammonia_molecules | sections exchanged | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 1.001 (1.00); 1.099 (1.10) |
| two_ammonia_molecules | sections exchanged | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 1.001 (1.00); 1.099 (1.10) |
| three_water_molecules_different_K | sections in order | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.390674 (reference 0.390674), largest force error 0.000000 |
| three_water_molecules_different_K | sections in order | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.390674 (reference 0.390674), largest force error 0.000000 |
| three_water_molecules_different_K | sections in order | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000004 |
| three_water_molecules_different_K | sections in order | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000004 |
| three_water_molecules_different_K | sections in order | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06); 1.010 (1.01) |
| three_water_molecules_different_K | sections in order | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06); 1.010 (1.01) |
| three_water_molecules_different_K | sections in order | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06); 1.010 (1.01) |
| three_water_molecules_different_K | sections in order | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06); 1.010 (1.01) |
| three_water_molecules_different_K | sections exchanged | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.390674 (reference 0.390674), largest force error 0.000000 |
| three_water_molecules_different_K | sections exchanged | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.390674 (reference 0.390674), largest force error 0.000000 |
| three_water_molecules_different_K | sections exchanged | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000004 |
| three_water_molecules_different_K | sections exchanged | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000004 |
| three_water_molecules_different_K | sections exchanged | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06); 1.010 (1.01) |
| three_water_molecules_different_K | sections exchanged | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06); 1.010 (1.01) |
| three_water_molecules_different_K | sections exchanged | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06); 1.010 (1.01) |
| three_water_molecules_different_K | sections exchanged | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.059 (1.06); 1.010 (1.01) |
| two_water_molecules_xTB | sections in order | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| two_water_molecules_xTB | sections in order | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| two_water_molecules_xTB | sections in order | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000002 |
| two_water_molecules_xTB | sections in order | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000002 |
| two_water_molecules_xTB | sections in order | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.057 (1.06) |
| two_water_molecules_xTB | sections in order | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.057 (1.06) |
| two_water_molecules_xTB | sections in order | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.057 (1.06) |
| two_water_molecules_xTB | sections in order | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.057 (1.06) |
| two_water_molecules_xTB | sections exchanged | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| two_water_molecules_xTB | sections exchanged | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| two_water_molecules_xTB | sections exchanged | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000002 |
| two_water_molecules_xTB | sections exchanged | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000002 |
| two_water_molecules_xTB | sections exchanged | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.057 (1.06) |
| two_water_molecules_xTB | sections exchanged | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.057 (1.06) |
| two_water_molecules_xTB | sections exchanged | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.057 (1.06) |
| two_water_molecules_xTB | sections exchanged | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.057 (1.06) |
| hydrazine_two_NH2_groups | sections in order | ENERGY_FORCE | 1 | WRONG: memory error before the timing report | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| hydrazine_two_NH2_groups | sections in order | ENERGY_FORCE | 2 | WRONG: memory error before the timing report | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| hydrazine_two_NH2_groups | sections in order | DEBUG | 1 | WRONG: sum of differences 0.000003, memory error at the end | right: sum of differences 0.000003 |
| hydrazine_two_NH2_groups | sections in order | DEBUG | 2 | WRONG: memory error before the timing report | right: sum of differences 0.000003 |
| hydrazine_two_NH2_groups | sections in order | GEO_OPT | 1 | WRONG: memory error before the timing report | right: 0.999 (1.00); 1.099 (1.10) |
| hydrazine_two_NH2_groups | sections in order | GEO_OPT | 2 | WRONG: memory error before the timing report | right: 0.999 (1.00); 1.099 (1.10) |
| hydrazine_two_NH2_groups | sections in order | MD | 1 | WRONG: 1.102 (1.00); 1.100 (1.10), memory error at the end | right: 1.000 (1.00); 1.100 (1.10) |
| hydrazine_two_NH2_groups | sections in order | MD | 2 | WRONG: memory error before the timing report | right: 1.000 (1.00); 1.100 (1.10) |
| hydrazine_two_NH2_groups | sections exchanged | ENERGY_FORCE | 1 | WRONG: memory error before the timing report | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| hydrazine_two_NH2_groups | sections exchanged | ENERGY_FORCE | 2 | WRONG: memory error before the timing report | right: energy 0.428528 (reference 0.428528), largest force error 0.000000 |
| hydrazine_two_NH2_groups | sections exchanged | DEBUG | 1 | WRONG: sum of differences 0.000003, memory error at the end | right: sum of differences 0.000003 |
| hydrazine_two_NH2_groups | sections exchanged | DEBUG | 2 | WRONG: memory error before the timing report | right: sum of differences 0.000003 |
| hydrazine_two_NH2_groups | sections exchanged | GEO_OPT | 1 | WRONG: memory error before the timing report | right: 0.999 (1.00); 1.099 (1.10) |
| hydrazine_two_NH2_groups | sections exchanged | GEO_OPT | 2 | WRONG: memory error before the timing report | right: 0.999 (1.00); 1.099 (1.10) |
| hydrazine_two_NH2_groups | sections exchanged | MD | 1 | WRONG: 1.000 (1.00); 1.000 (1.10), memory error at the end | right: 1.000 (1.00); 1.100 (1.10) |
| hydrazine_two_NH2_groups | sections exchanged | MD | 2 | WRONG: memory error before the timing report | right: 1.000 (1.00); 1.100 (1.10) |
| ethane_two_CH3_groups | sections in order | ENERGY_FORCE | 1 | WRONG: energy 1.456994 (reference 1.007040), largest force error 7.016036, memory error at the end | right: energy 1.007040 (reference 1.007040), largest force error 0.000000 |
| ethane_two_CH3_groups | sections in order | ENERGY_FORCE | 2 | WRONG: memory error before the timing report | right: energy 1.007040 (reference 1.007040), largest force error 0.000000 |
| ethane_two_CH3_groups | sections in order | DEBUG | 1 | WRONG: sum of differences 0.000006, memory error at the end | right: sum of differences 0.000006 |
| ethane_two_CH3_groups | sections in order | DEBUG | 2 | WRONG: memory error before the timing report | right: sum of differences 0.000006 |
| ethane_two_CH3_groups | sections in order | GEO_OPT | 1 | WRONG: memory error before the timing report | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups | sections in order | GEO_OPT | 2 | WRONG: memory error before the timing report | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups | sections in order | MD | 1 | WRONG: 1.171 (1.07); 1.170 (1.17), memory error at the end | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups | sections in order | MD | 2 | WRONG: memory error before the timing report | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups | sections exchanged | ENERGY_FORCE | 1 | WRONG: memory error before the timing report | right: energy 1.007040 (reference 1.007040), largest force error 0.000000 |
| ethane_two_CH3_groups | sections exchanged | ENERGY_FORCE | 2 | WRONG: memory error before the timing report | right: energy 1.007040 (reference 1.007040), largest force error 0.000000 |
| ethane_two_CH3_groups | sections exchanged | DEBUG | 1 | WRONG: memory error before the timing report | right: sum of differences 0.000006 |
| ethane_two_CH3_groups | sections exchanged | DEBUG | 2 | WRONG: memory error before the timing report | right: sum of differences 0.000006 |
| ethane_two_CH3_groups | sections exchanged | GEO_OPT | 1 | WRONG: memory error before the timing report | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups | sections exchanged | GEO_OPT | 2 | WRONG: memory error before the timing report | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups | sections exchanged | MD | 1 | WRONG: 1.070 (1.07); 1.073 (1.17), memory error at the end | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups | sections exchanged | MD | 2 | WRONG: memory error before the timing report | right: 1.070 (1.07); 1.170 (1.17) |
| water_restraint_and_water_constraint | sections in order | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.121416 (reference 0.121416), largest force error 0.000000 |
| water_restraint_and_water_constraint | sections in order | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.121416 (reference 0.121416), largest force error 0.000000 |
| water_restraint_and_water_constraint | sections in order | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000001 |
| water_restraint_and_water_constraint | sections in order | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000001 |
| water_restraint_and_water_constraint | sections in order | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.060 (1.06) |
| water_restraint_and_water_constraint | sections in order | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.060 (1.06) |
| water_restraint_and_water_constraint | sections exchanged | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.121416 (reference 0.121416), largest force error 0.000000 |
| water_restraint_and_water_constraint | sections exchanged | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.121416 (reference 0.121416), largest force error 0.000000 |
| water_restraint_and_water_constraint | sections exchanged | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000001 |
| water_restraint_and_water_constraint | sections exchanged | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000001 |
| water_restraint_and_water_constraint | sections exchanged | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.060 (1.06) |
| water_restraint_and_water_constraint | sections exchanged | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.961 (0.96); 1.060 (1.06) |
| water_and_hydrogen_sulfide | sections in order | ENERGY_FORCE | 1 | right: energy 0.198194 (reference 0.198194), largest force error 0.000000 | right: energy 0.198194 (reference 0.198194), largest force error 0.000000 |
| water_and_hydrogen_sulfide | sections in order | ENERGY_FORCE | 2 | right: energy 0.198194 (reference 0.198194), largest force error 0.000000 | right: energy 0.198194 (reference 0.198194), largest force error 0.000000 |
| water_and_hydrogen_sulfide | sections in order | DEBUG | 1 | right: sum of differences 0.000002 | right: sum of differences 0.000002 |
| water_and_hydrogen_sulfide | sections in order | DEBUG | 2 | right: sum of differences 0.000002 | right: sum of differences 0.000002 |
| water_and_hydrogen_sulfide | sections in order | GEO_OPT | 1 | right: 0.960 (0.96); 1.340 (1.34) | right: 0.960 (0.96); 1.340 (1.34) |
| water_and_hydrogen_sulfide | sections in order | GEO_OPT | 2 | right: 0.960 (0.96); 1.340 (1.34) | right: 0.960 (0.96); 1.340 (1.34) |
| water_and_hydrogen_sulfide | sections in order | MD | 1 | right: 0.960 (0.96); 1.340 (1.34) | right: 0.960 (0.96); 1.340 (1.34) |
| water_and_hydrogen_sulfide | sections in order | MD | 2 | right: 0.960 (0.96); 1.340 (1.34) | right: 0.960 (0.96); 1.340 (1.34) |
| water_and_hydrogen_sulfide | sections exchanged | ENERGY_FORCE | 1 | right: energy 0.198194 (reference 0.198194), largest force error 0.000000 | right: energy 0.198194 (reference 0.198194), largest force error 0.000000 |
| water_and_hydrogen_sulfide | sections exchanged | ENERGY_FORCE | 2 | right: energy 0.198194 (reference 0.198194), largest force error 0.000000 | right: energy 0.198194 (reference 0.198194), largest force error 0.000000 |
| water_and_hydrogen_sulfide | sections exchanged | DEBUG | 1 | right: sum of differences 0.000002 | right: sum of differences 0.000002 |
| water_and_hydrogen_sulfide | sections exchanged | DEBUG | 2 | right: sum of differences 0.000002 | right: sum of differences 0.000002 |
| water_and_hydrogen_sulfide | sections exchanged | GEO_OPT | 1 | right: 0.960 (0.96); 1.340 (1.34) | right: 0.960 (0.96); 1.340 (1.34) |
| water_and_hydrogen_sulfide | sections exchanged | GEO_OPT | 2 | right: 0.960 (0.96); 1.340 (1.34) | right: 0.960 (0.96); 1.340 (1.34) |
| water_and_hydrogen_sulfide | sections exchanged | MD | 1 | right: 0.960 (0.96); 1.340 (1.34) | right: 0.960 (0.96); 1.340 (1.34) |
| water_and_hydrogen_sulfide | sections exchanged | MD | 2 | right: 0.960 (0.96); 1.340 (1.34) | right: 0.960 (0.96); 1.340 (1.34) |
| ammonia_and_phosphine | sections in order | ENERGY_FORCE | 1 | right: energy 0.460667 (reference 0.460667), largest force error 0.000000 | right: energy 0.460667 (reference 0.460667), largest force error 0.000000 |
| ammonia_and_phosphine | sections in order | ENERGY_FORCE | 2 | right: energy 0.460667 (reference 0.460667), largest force error 0.000000 | right: energy 0.460667 (reference 0.460667), largest force error 0.000000 |
| ammonia_and_phosphine | sections in order | DEBUG | 1 | right: sum of differences 0.000006 | right: sum of differences 0.000006 |
| ammonia_and_phosphine | sections in order | DEBUG | 2 | right: sum of differences 0.000006 | right: sum of differences 0.000006 |
| ammonia_and_phosphine | sections in order | GEO_OPT | 1 | right: 1.000 (1.00); 1.420 (1.42) | right: 1.000 (1.00); 1.420 (1.42) |
| ammonia_and_phosphine | sections in order | GEO_OPT | 2 | right: 1.000 (1.00); 1.420 (1.42) | right: 1.000 (1.00); 1.420 (1.42) |
| ammonia_and_phosphine | sections in order | MD | 1 | right: 1.000 (1.00); 1.420 (1.42) | right: 1.000 (1.00); 1.420 (1.42) |
| ammonia_and_phosphine | sections in order | MD | 2 | right: 1.000 (1.00); 1.420 (1.42) | right: 1.000 (1.00); 1.420 (1.42) |
| ammonia_and_phosphine | sections exchanged | ENERGY_FORCE | 1 | right: energy 0.460667 (reference 0.460667), largest force error 0.000000 | right: energy 0.460667 (reference 0.460667), largest force error 0.000000 |
| ammonia_and_phosphine | sections exchanged | ENERGY_FORCE | 2 | right: energy 0.460667 (reference 0.460667), largest force error 0.000000 | right: energy 0.460667 (reference 0.460667), largest force error 0.000000 |
| ammonia_and_phosphine | sections exchanged | DEBUG | 1 | right: sum of differences 0.000006 | right: sum of differences 0.000006 |
| ammonia_and_phosphine | sections exchanged | DEBUG | 2 | right: sum of differences 0.000006 | right: sum of differences 0.000006 |
| ammonia_and_phosphine | sections exchanged | GEO_OPT | 1 | right: 1.000 (1.00); 1.420 (1.42) | right: 1.000 (1.00); 1.420 (1.42) |
| ammonia_and_phosphine | sections exchanged | GEO_OPT | 2 | right: 1.000 (1.00); 1.420 (1.42) | right: 1.000 (1.00); 1.420 (1.42) |
| ammonia_and_phosphine | sections exchanged | MD | 1 | right: 1.000 (1.00); 1.420 (1.42) | right: 1.000 (1.00); 1.420 (1.42) |
| ammonia_and_phosphine | sections exchanged | MD | 2 | right: 1.000 (1.00); 1.420 (1.42) | right: 1.000 (1.00); 1.420 (1.42) |
| two_water_molecules_same_distances | sections in order | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.614223 (reference 0.614223), largest force error 0.000000 |
| two_water_molecules_same_distances | sections in order | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.614223 (reference 0.614223), largest force error 0.000000 |
| two_water_molecules_same_distances | sections in order | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000003 |
| two_water_molecules_same_distances | sections in order | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000003 |
| two_water_molecules_same_distances | sections in order | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 1.059 (1.06); 1.059 (1.06) |
| two_water_molecules_same_distances | sections in order | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 1.059 (1.06); 1.059 (1.06) |
| two_water_molecules_same_distances | sections in order | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 1.059 (1.06); 1.059 (1.06) |
| two_water_molecules_same_distances | sections in order | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 1.059 (1.06); 1.059 (1.06) |
| two_water_molecules_same_distances | sections exchanged | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.614223 (reference 0.614223), largest force error 0.000000 |
| two_water_molecules_same_distances | sections exchanged | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.614223 (reference 0.614223), largest force error 0.000000 |
| two_water_molecules_same_distances | sections exchanged | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000003 |
| two_water_molecules_same_distances | sections exchanged | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000003 |
| two_water_molecules_same_distances | sections exchanged | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 1.059 (1.06); 1.059 (1.06) |
| two_water_molecules_same_distances | sections exchanged | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 1.059 (1.06); 1.059 (1.06) |
| two_water_molecules_same_distances | sections exchanged | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 1.059 (1.06); 1.059 (1.06) |
| two_water_molecules_same_distances | sections exchanged | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 1.059 (1.06); 1.059 (1.06) |
| two_water_molecules_constraints | sections in order | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.060 (1.06) |
| two_water_molecules_constraints | sections in order | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.060 (1.06) |
| two_water_molecules_constraints | sections exchanged | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.060 (1.06) |
| two_water_molecules_constraints | sections exchanged | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 0.960 (0.96); 1.060 (1.06) |
| ethane_two_CH3_groups_constraints | sections in order | MD | 1 | WRONG: 1.070 (1.07); 1.170 (1.17), memory error at the end | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups_constraints | sections in order | MD | 2 | WRONG: memory error before the timing report | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups_constraints | sections exchanged | MD | 1 | WRONG: 1.070 (1.07); 1.170 (1.17), memory error at the end | right: 1.070 (1.07); 1.170 (1.17) |
| ethane_two_CH3_groups_constraints | sections exchanged | MD | 2 | WRONG: memory error before the timing report | right: 1.070 (1.07); 1.170 (1.17) |
| triangle_of_three_water_molecules | sections in order | ENERGY_FORCE | 1 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.848128 (reference 0.848128), largest force error 0.000000 |
| triangle_of_three_water_molecules | sections in order | ENERGY_FORCE | 2 | WRONG: stops at the start: atoms DO NOT match | right: energy 0.848128 (reference 0.848128), largest force error 0.000000 |
| triangle_of_three_water_molecules | sections in order | DEBUG | 1 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000000 |
| triangle_of_three_water_molecules | sections in order | DEBUG | 2 | WRONG: stops at the start: atoms DO NOT match | right: sum of differences 0.000000 |
| triangle_of_three_water_molecules | sections in order | GEO_OPT | 1 | WRONG: stops at the start: atoms DO NOT match | right: 3.200 (3.20) |
| triangle_of_three_water_molecules | sections in order | GEO_OPT | 2 | WRONG: stops at the start: atoms DO NOT match | right: 3.200 (3.20) |
| triangle_of_three_water_molecules | sections in order | MD | 1 | WRONG: stops at the start: atoms DO NOT match | right: 3.200 (3.20) |
| triangle_of_three_water_molecules | sections in order | MD | 2 | WRONG: stops at the start: atoms DO NOT match | right: 3.200 (3.20) |
