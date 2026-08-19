const fs = require('fs');

const markdownPages = {
  'CQC-19_Stun_Lance': `## Detailed Weapon Statistics

| CQC-19 Stun Lance |         |
| ----------------- | ------- |
| Fire Rate         | 117 rpm |
| Recoil            | 0       |
| Ergonomics        | 0       |
| Attacks           |         |
| Stun Lance        | Damage  |

| Stun Lance       |                                                                                                                                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage           |                                                                                                                                                                                                  |
| Element          | Melee                                                                                                                                                                                            |
| Standard         | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [165 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable      | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [83 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                        |
| Penetration      |                                                                                                                                                                                                  |
| Direct           | [![](/images/Armor_AP3_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Slight Angle     | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Large Angle      | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Extreme Angle    | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Special Effects  |                                                                                                                                                                                                  |
| Status           | [Stun Large](about:/wiki/Status%5FEffects#Stun%5FLarge "Status Effects")                                                                                                                         |
| Status Strength  | 5                                                                                                                                                                                                |
| Demolition Force | 10                                                                                                                                                                                               |
| Stagger Force    | 35                                                                                                                                                                                               |
| Push Force       | 30                                                                                                                                                                                               |`,

  'CQC-30_Stun_Baton': `## Detailed Weapon Statistics

| CQC-30 Stun Baton |         |
| ----------------- | ------- |
| Fire Rate         | 150 rpm |
| Recoil            | 0       |
| Ergonomics        | 0       |
| Attacks           |         |
| Stun Baton        | Damage  |

| Stun Baton       |                                                                                                                                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage           |                                                                                                                                                                                                  |
| Element          | Melee                                                                                                                                                                                            |
| Standard         | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [120 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable      | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [60 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                        |
| Penetration      |                                                                                                                                                                                                  |
| Direct           | [![](/images/Armor_AP3_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Slight Angle     | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Large Angle      | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Extreme Angle    | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Special Effects  |                                                                                                                                                                                                  |
| Status           | [Stun Large](about:/wiki/Status%5FEffects#Stun%5FLarge "Status Effects")                                                                                                                         |
| Status Strength  | 5                                                                                                                                                                                                |
| Demolition Force | 10                                                                                                                                                                                               |
| Stagger Force    | 35                                                                                                                                                                                               |
| Push Force       | 30                                                                                                                                                                                               |`,

  'CQC-5_Combat_Hatchet': `## Detailed Weapon Statistics

| CQC-5 Combat Hatchet |         |
| -------------------- | ------- |
| Fire Rate            | 100 rpm |
| Recoil               | 0       |
| Ergonomics           | 0       |
| Attacks              |         |
| Combat Hatchet       | Damage  |

| Combat Hatchet   |                                                                                                                                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage           |                                                                                                                                                                                                  |
| Element          | Melee                                                                                                                                                                                            |
| Standard         | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [240 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable      | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [120 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| Penetration      |                                                                                                                                                                                                  |
| Direct           | [![](/images/Armor_AP3_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Slight Angle     | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Large Angle      | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Extreme Angle    | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Special Effects  |                                                                                                                                                                                                  |
| Demolition Force | 10                                                                                                                                                                                               |
| Stagger Force    | 25                                                                                                                                                                                               |
| Push Force       | 30                                                                                                                                                                                               |`,

  'CQC-73_Entrenchment_Tool': `## Detailed Weapon Statistics

| CQC-73 Entrenchment Tool |         |
| ------------------------ | ------- |
| Fire Rate                | 150 rpm |
| Recoil                   | 0       |
| Ergonomics               | 0       |
| Capacity                 | 0       |
| Reload Time              | 0 s     |
| Tactical Reload          | 0 s     |
| Spare Magazines          | 0       |
| Attacks                  |         |
| CQC-73 Entrenchment Tool | Damage  |

| CQC-73 Entrenchment Tool |                                                                                                                                                                                                  |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage                   |                                                                                                                                                                                                  |
| Element                  | Melee                                                                                                                                                                                            |
| Standard                 | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [165 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable              | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [55 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                        |
| Penetration              |                                                                                                                                                                                                  |
| Direct                   | [![](/images/Armor_AP3_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Slight Angle             | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Large Angle              | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Extreme Angle            | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Special Effects          |                                                                                                                                                                                                  |
| Demolition Force         | 10                                                                                                                                                                                               |
| Stagger Force            | 25                                                                                                                                                                                               |
| Push Force               | 30                                                                                                                                                                                               |`,

  'CQC-42_Machete': `## Detailed Weapon Statistics

| CQC-42 Machete |        |
| -------------- | ------ |
| Fire Rate      | 72 rpm |
| Recoil         | 0      |
| Ergonomics     | 0      |
| Attacks        |        |
| Machete        | Damage |

| Machete          |                                                                                                                                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage           |                                                                                                                                                                                                  |
| Element          | Melee                                                                                                                                                                                            |
| Standard         | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [300 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable      | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [150 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| Penetration      |                                                                                                                                                                                                  |
| Direct           | [![](/images/Armor_AP3_Icon.png)](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Slight Angle     | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Large Angle      | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Extreme Angle    | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Special Effects  |                                                                                                                                                                                                  |
| Demolition Force | 10                                                                                                                                                                                               |
| Stagger Force    | 30                                                                                                                                                                                               |
| Push Force       | 10                                                                                                                                                                                               |`,

  'P-11_Stim_Pistol': `## Weapon Statistics

| P-11 STIM PISTOL     |                     |
| -------------------- | ------------------- |
| Fire Rate            | 70 rpm              |
| Recoil               | 5.5                 |
| Horizontal Recoil    | 3.5                 |
| Vertical Recoil      | 7.5                 |
| Spread               | ↔[5.00] ↕[5.00]     |
| Sway                 | 1                   |
| Ergonomics           | 100                 |
| Capacity             | 6                   |
| Spare Rounds         | 24                  |
| Starting Rounds      | 18                  |
| Rounds from Supply   | 18                  |
| Rounds from Ammo Box | 9                   |
| Attacks              |                     |
| *                    | Projectile          |

| P-11 P               |         |
| -------------------- | ------- |
| Projectile           |         |
| Mass                 | 1 g     |
| Initial Velocity     | 300 m/s |
| Drag Factor          | 10%     |
| Gravity Factor       | 100%    |
| Penetration Slowdown | 100%    |`,

  'P-72_Crisper': `## Detailed Weapon Statistics

| P-72 CRISPER       |                     |
| ------------------ | ------------------- |
| Recoil             | 1.5                 |
| Horizontal Recoil  | 1.5                 |
| Vertical Recoil    | 1.5                 |
| Spread             | ↔[1.00] ↕[1.00]     |
| Sway               | 1                   |
| Ergonomics         | 95                  |
| Capacity           | 50                  |
| Spare Magazines    | 4                   |
| Starting Magazines | 2                   |
| Mags from Supply   | 6                   |
| Mags from Ammo Box | 3                   |
| Attacks            |                     |
| *                  | Spray               |

| P-72 CRISPER S   |                                                                                                                                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage           |                                                                                                                                                                                                  |
| Element          | Fire                                                                                                                                                                                             |
| Standard         | [![](/images/Damage_Fire_Icon.svg)](/wiki/Damage "Damage") [2 Fire](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                           |
| vs. Durable      | [![](/images/Damage_Fire_Icon.svg)](/wiki/Damage "Damage") [2 Fire](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                           |
| Penetration      |                                                                                                                                                                                                  |
| Direct           | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Slight Angle     | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Large Angle      | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Extreme Angle    | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Demolition Force | 10                                                                                                                                                                                               |
| Stagger Force    | 5                                                                                                                                                                                                |
| Push Force       | 5                                                                                                                                                                                                |`,

  'LAS-7_Dagger': `## Detailed Weapon Statistics

| LAS-7 DAGGER            |                                                                                                                                                                                                                                                                                                                            |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Recoil                  | 0                                                                                                                                                                                                                                                                                                                          |
| Horizontal Recoil       | 0                                                                                                                                                                                                                                                                                                                          |
| Vertical Recoil         | 0                                                                                                                                                                                                                                                                                                                          |
| Spread                  | ↔[10.00] ↕[10.00]                                                                                                                                                                                                                                                                                                      |
| Sway                    | 1                                                                                                                                                                                                                                                                                                                          |
| Ergonomics              | 95                                                                                                                                                                                                                                                                                                                         |
| Spare Magazines         | 3                                                                                                                                                                                                                                                                                                                          |
| Starting Magazines      | 3                                                                                                                                                                                                                                                                                                                          |
| Mags from Supply        | 6                                                                                                                                                                                                                                                                                                                          |
| Mags from Ammo Box      | 3                                                                                                                                                                                                                                                                                                                          |
| Beam Fire Rate          | 60 rpm                                                                                                                                                                                                                                                                                                                     |
| Attacks                 |                                                                                                                                                                                                                                                                                                                            |
| *                       | Beam                                                                                                                                                                                                                                                                                                                       |

| LAS-7 DAGGER B   |                                                                                                                                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Beam             |                                                                                                                                                                                                  |
| Beam Range       | 1000 m                                                                                                                                                                                           |
| Damage           |                                                                                                                                                                                                  |
| Standard         | [![](/images/Damage_Laser_Icon.svg)](/wiki/Damage "Damage") [250 Laser](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable      | [![](/images/Damage_Laser_Icon.svg)](/wiki/Damage "Damage") [50 Laser](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                        |
| Penetration      |                                                                                                                                                                                                  |
| Direct           | [![](/images/Armor_AP2_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Light](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Slight Angle     | [![](/images/Armor_AP2_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Light](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Large Angle      | [![](/images/Armor_AP2_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Light](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Extreme Angle    | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Demolition Force | 10                                                                                                                                                                                               |
| Stagger Force    | 0                                                                                                                                                                                                |
| Push Force       | 0                                                                                                                                                                                                |`,

  'FLAM-40_Flamethrower': `## Detailed Weapon Statistics

| FLAM-40 FLAMETHROWER |                       |
| -------------------- | --------------------- |
| Recoil               | 1.25                  |
| Horizontal Recoil    | 0                     |
| Vertical Recoil      | 2.5                   |
| Spread               | ↔[10.00] ↕[10.00]     |
| Sway                 | 1                     |
| Ergonomics           | 5                     |
| Capacity             | 150                   |
| Spare Magazines      | 5                     |
| Starting Magazines   | 3                     |
| Mags from Supply     | 6                     |
| Mags from Ammo Box   | 3                     |
| Attacks              |                       |
| *                    | Spray                 |

| FLAM-40 FLAMETHROWER S |                                                                                                                                                                                              |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Damage                 |                                                                                                                                                                                              |
| Element                | Fire                                                                                                                                                                                         |
| Standard               | [![](/images/Damage_Fire_Icon.svg)](/wiki/Damage "Damage") [2 Fire](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable            | [![](/images/Damage_Fire_Icon.svg)](/wiki/Damage "Damage") [2 Fire](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| Penetration            |                                                                                                                                                                                              |
| Direct                 | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Slight Angle           | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Large Angle            | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Extreme Angle          | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Demolition Force       | 10                                                                                                                                                                                           |
| Stagger Force          | 5                                                                                                                                                                                            |
| Push Force             | 5                                                                                                                                                                                            |`,

  'LAS-98_Laser_Cannon': `## Detailed Weapon Statistics

| LAS-98 LASER CANNON  |                                                                                                                                                                                                                                                                                                                               |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Recoil               | 0                                                                                                                                                                                                                                                                                                                             |
| Horizontal Recoil    | 0                                                                                                                                                                                                                                                                                                                             |
| Vertical Recoil      | 0                                                                                                                                                                                                                                                                                                                             |
| Spread               | ↔[10.00] ↕[10.00]                                                                                                                                                                                                                                                                                                             |
| Sway                 | 1                                                                                                                                                                                                                                                                                                                             |
| Ergonomics           | 45                                                                                                                                                                                                                                                                                                                            |
| Spare Magazines      | 2                                                                                                                                                                                                                                                                                                                             |
| Starting Magazines   | 2                                                                                                                                                                                                                                                                                                                             |
| Mags from Supply     | 6                                                                                                                                                                                                                                                                                                                             |
| Mags from Ammo Box   | 3                                                                                                                                                                                                                                                                                                                             |
| Beam Fire Rate       | 60 rpm                                                                                                                                                                                                                                                                                                                        |
| Attacks              |                                                                                                                                                                                                                                                                                                                             |
| *                    | Beam                                                                                                                                                                                                                                                                                                                          |

| LAS-98 LASER CANNON B |                                                                                                                                                                                                  |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Beam                  |                                                                                                                                                                                                  |
| Beam Range            | 1500 m                                                                                                                                                                                           |
| Damage                |                                                                                                                                                                                                  |
| Standard              | [![](/images/Damage_Laser_Icon.svg)](/wiki/Damage "Damage") [350 Laser](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable           | [![](/images/Damage_Laser_Icon.svg)](/wiki/Damage "Damage") [200 Laser](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                        |
| Penetration           |                                                                                                                                                                                                  |
| Direct                | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Slight Angle          | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Large Angle           | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Extreme Angle         | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Demolition Force      | 20                                                                                                                                                                                               |
| Stagger Force         | 0                                                                                                                                                                                                |
| Push Force            | 0                                                                                                                                                                                                |`,

  'ARC-3_Arc_Thrower': `## Detailed Weapon Statistics

| ARC-3 ARC THROWER   |    
| ------------------- | 
| Fire Rate           | 60 rpm
| Recoil              | 45
| Horizontal Recoil   | 45
| Vertical Recoil     | 45
| Ergonomics          | 50
| Capacity            | ∞
| Attacks             |    
| *                   | Projectile

| ARC-3 ARC THROWER P   |         |
| --------------------- | ------- |
| Projectile            |         |
| Mass                  | 15 g    |
| Initial Velocity      | 6000 m/s|
| Drag Factor           | 0%      |
| Gravity Factor        | 0%      |
| Penetration Slowdown  | 25%     |

| ARC-3 ARC THROWER S   |                                                                                                                                                                                                  |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage                |                                                                                                                                                                                                  |
| Element               | Electric                                                                                                                                                                                        |
| Standard              | [![](/images/Damage_Electric_Icon.svg)](/wiki/Damage "Damage") [250 Electric](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable           | [![](/images/Damage_Electric_Icon.svg)](/wiki/Damage "Damage") [100 Electric](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                        |
| Penetration           |                                                                                                                                                                                                  |
| Direct                | [![](/images/Armor_AP5_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Anti-Tank III](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage"))  |
| Slight Angle          | [![](/images/Armor_AP5_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Anti-Tank III](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage"))  |
| Large Angle           | [![](/images/Armor_AP5_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Anti-Tank III](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage"))  |
| Extreme Angle         | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage"))   |
| Demolition Force      | 20                                                                                                                                                                                               |
| Stagger Force         | 35                                                                                                                                                                                               |
| Push Force            | 10                                                                                                                                                                                               |`,

  'CQC-72_Entrenchment_Tool': `## Detailed Weapon Statistics

| CQC-72 Entrenchment Tool |         |
| ------------------------ | ------- |
| Fire Rate                | 150 rpm |
| Recoil                   | 0       |
| Ergonomics               | 0       |
| Capacity                 | 0       |
| Spare Magazines          | 0       |
| Attacks                  |         |
| CQC-72 Entrenchment Tool | Damage  |

| CQC-72 Entrenchment Tool |                                                                                                                                                                                                  |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage                   |                                                                                                                                                                                                  |
| Element                  | Melee                                                                                                                                                                                            |
| Standard                 | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [165 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable              | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [55 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                        |
| Penetration              |                                                                                                                                                                                                  |
| Direct                   | [![](/images/Armor_AP3_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Slight Angle             | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Large Angle              | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Extreme Angle            | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Demolition Force         | 10                                                                                                                                                                                               |
| Stagger Force            | 25                                                                                                                                                                                               |
| Push Force               | 30                                                                                                                                                                                               |`,

  'TX-41_Sterilizer': `## Detailed Weapon Statistics

| TX-41 STERILIZER    |                       |
| ------------------- | --------------------- |
| Recoil              | 1.25                  |
| Horizontal Recoil   | 0                     |
| Vertical Recoil     | 2.5                   |
| Spread              | ↔[10.00] ↕[10.00]     |
| Sway                | 1                     |
| Ergonomics          | 20                    |
| Capacity            | 125                   |
| Spare Magazines     | 4                     |
| Starting Magazines  | 3                     |
| Mags from Supply    | 6                     |
| Mags from Ammo Box  | 3                     |
| Attacks             |                       |
| *                   | Spray                 |

| TX-41 STERILIZER S |                                                                                                                                                                                                  |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage             |                                                                                                                                                                                                  |
| Element            | Caustic                                                                                                                                                                                         |
| Standard           | [![](/images/Damage_Caustic_Icon.svg)](/wiki/Damage "Damage") [1 Caustic](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable        | [![](/images/Damage_Caustic_Icon.svg)](/wiki/Damage "Damage") [1 Caustic](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| Penetration        |                                                                                                                                                                                                  |
| Direct             | [![](/images/Armor_AP3_Icon.png)](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Anti-Tank I](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")) |
| Slight Angle       | [![](/images/Armor_AP3_Icon.png)](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Anti-Tank I](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")) |
| Large Angle        | [![](/images/Armor_AP3_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Anti-Tank I](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")) |
| Extreme Angle      | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")) |
| Demolition Force   | 5                                                                                                                                                                                               |
| Stagger Force      | 10                                                                                                                                                                                               |
| Push Force         | 5                                                                                                                                                                                               |`,

  'MS-11_Solo_Silo': `## Detailed Weapon Statistics

| MS-11 SOLO SILO     |                     |
| ------------------- | ------------------- |
| Damage              | 2500                |
| Armor Damage        | 2500                |
| Penetration         |                     |
| Direct              | Anti-Tank III       |
| Slight Angle        | Anti-Tank III       |
| Large Angle         | Anti-Tank III       |
| Extreme Angle       | Anti-Tank III       |
| Demolition Force    | 40                  |
| Stagger Force       | 100                 |
| Push Force          | 40                  |`,

  'CQC-9_Defoliation_Tool': `## Detailed Weapon Statistics

| CQC-9 DEFYOLIATION TOOL |         |
| ---------------------- | ------- |
| Fire Rate              | 400 rpm |
| Recoil                 | 0       |
| Ergonomics             | 0       |
| Attacks                |         |
| CQC-9 Defoliation Tool | Damage  |

| CQC-9 DEFYOLIATION TOOL |                                                                                                                                                                                                  |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage                  |                                                                                                                                                                                                  |
| Element                 | Melee                                                                                                                                                                                            |
| Standard                | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [450 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable             | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [225 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| Penetration             |                                                                                                                                                                                                  |
| Direct                  | [![](/images/Armor_AP3_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Slight Angle            | [![](/images/Armor_AP3_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Large Angle             | [![](/images/Armor_AP3_Icon.png)](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Extreme Angle           | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Demolition Force        | 10                                                                                                                                                                                               |
| Stagger Force           | 10                                                                                                                                                                                               |
| Push Force              | 30                                                                                                                                                                                               |`,

  'B/MD_C4_Pack': `## Detailed Weapon Statistics

| B/MD C4 PACK     |                     |
| ---------------- | ------------------- |
| Damage          | 2000                |
| Armor Damage    | 2000                |
| Penetration     |                     |
| Direct          | Anti-Tank III       |
| Slight Angle    | Anti-Tank III       |
| Large Angle     | Anti-Tank III       |
| Extreme Angle   | Anti-Tank III       |
| Demolition Force| 40                  |
| Stagger Force   | 30                  |
| Push Force      | 40                  |`,

  'CQC-20_Breaching_Hammer': `## Detailed Weapon Statistics

| CQC-20 BREACHING HAMMER |         |
| ----------------------- | ------- |
| Fire Rate               | 150 rpm |
| Recoil                  | 0       |
| Ergonomics              | 0       |
| Capacity                | 1       |
| Spare Magazines         | 7       |
| Attacks                 |         |
| CQC-20 Breaching Hammer | Damage  |

| CQC-20 BREACHING HAMMER |                                                                                                                                                                                                  |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage                  |                                                                                                                                                                                                  |
| Element                 | Melee                                                                                                                                                                                            |
| Standard                | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [300 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable             | [![](/images/Damage_Melee_Icon.svg)](/wiki/Damage "Damage") [150 Melee](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| Penetration             |                                                                                                                                                                                                  |
| Direct                  | [![](/images/Armor_AP3_Icon.png)](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Medium](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")    |
| Slight Angle            | [![](/images/Armor_AP0_Icon.png)](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Large Angle             | [![](/images/Armor_AP0_Icon.png)](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Extreme Angle           | [![](/images/Armor_AP0_Icon.png)](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Demolition Force        | 30                                                                                                                                                                                               |
| Stagger Force           | 40                                                                                                                                                                                               |
| Push Force              | 10                                                                                                                                                                                               |`,

  'B/FLAM-80_Cremator': `## Detailed Weapon Statistics

| B/FLAM-80 CREMATOR  |                       |
| ------------------- | --------------------- |
| Recoil              | 1.25                  |
| Horizontal Recoil   | 0                     |
| Vertical Recoil     | 2.5                   |
| Spread              | ↔[10.00] ↕[10.00]     |
| Sway                | 1                     |
| Ergonomics          | 5                     |
| Capacity            | 500                   |
| Attacks             |                       |
| *                   | Spray                 |

| B/FLAM-80 CREMATOR S |                                                                                                                                                                                                  |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage               |                                                                                                                                                                                                  |
| Element              | Fire                                                                                                                                                                                             |
| Standard             | [![](/images/Damage_Fire_Icon.svg)](/wiki/Damage "Damage") [3 Fire](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                           |
| vs. Durable          | [![](/images/Damage_Fire_Icon.svg)](/wiki/Damage "Damage") [3 Fire](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                           |
| Penetration          |                                                                                                                                                                                                  |
| Direct               | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Slight Angle         | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Large Angle          | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Extreme Angle        | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Demolition Force     | 10                                                                                                                                                                                               |
| Stagger Force        | 5                                                                                                                                                                                                |
| Push Force           | 5                                                                                                                                                                                                |`,

  'LAS-5_Scythe': `## Detailed Weapon Statistics

| LAS-5 SCYTHE            |                                                                                                                                                                                                                                                                                                                               |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Recoil                  | 0                                                                                                                                                                                                                                                                                                                             |
| Horizontal Recoil       | 0                                                                                                                                                                                                                                                                                                                             |
| Vertical Recoil         | 0                                                                                                                                                                                                                                                                                                                             |
| Spread                  | ↔[10.00] ↕[10.00]                                                                                                                                                                                                                                                                                                             |
| Sway                    | 1                                                                                                                                                                                                                                                                                                                             |
| Ergonomics              | 65                                                                                                                                                                                                                                                                                                                            |
| Spare Magazines         | 4                                                                                                                                                                                                                                                                                                                             |
| Starting Magazines      | 3                                                                                                                                                                                                                                                                                                                             |
| Mags from Supply        | 6                                                                                                                                                                                                                                                                                                                             |
| Mags from Ammo Box      | 3                                                                                                                                                                                                                                                                                                                             |
| Beam Fire Rate          | 60 rpm                                                                                                                                                                                                                                                                                                                        |
| Attacks                 |                                                                                                                                                                                                                                                                                                                             |
| *                       | Beam                                                                                                                                                                                                                                                                                                                          |

| LAS-5 SCYTHE B   |                                                                                                                                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Beam             |                                                                                                                                                                                                  |
| Beam Range       | 1000 m                                                                                                                                                                                           |
| Damage           |                                                                                                                                                                                                  |
| Standard         | [![](/images/Damage_Laser_Icon.svg)](/wiki/Damage "Damage") [350 Laser](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                       |
| vs. Durable      | [![](/images/Damage_Laser_Icon.svg)](/wiki/Damage "Damage") [70 Laser](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                        |
| Penetration      |                                                                                                                                                                                                  |
| Direct           | [![](/images/Armor_AP2_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Light](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Slight Angle     | [![](/images/Armor_AP2_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Light](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Large Angle      | [![](/images/Armor_AP2_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Light](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Extreme Angle    | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Demolition Force | 10                                                                                                                                                                                               |
| Stagger Force    | 0                                                                                                                                                                                                |
| Push Force       | 0                                                                                                                                                                                                |`,

  'FLAM-66_Torcher': `## Detailed Weapon Statistics

| FLAM-66 TORCHER    |                       |
| ------------------ | --------------------- |
| Recoil             | 0.75                  |
| Horizontal Recoil  | 0                     |
| Vertical Recoil    | 1.5                   |
| Spread             | ↔[1.00] ↕[1.00]       |
| Sway               | 1                     |
| Ergonomics         | 45                    |
| Capacity           | 100                   |
| Spare Magazines    | 6                     |
| Starting Magazines | 3                     |
| Mags from Supply   | 6                     |
| Mags from Ammo Box | 3                     |
| Attacks            |                       |
| *                  | Spray                 |

| FLAM-66 TORCHER S |                                                                                                                                                                                                  |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Damage            |                                                                                                                                                                                                  |
| Element           | Fire                                                                                                                                                                                             |
| Standard          | [![](/images/Damage_Fire_Icon.svg)](/wiki/Damage "Damage") [2 Fire](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                           |
| vs. Durable       | [![](/images/Damage_Fire_Icon.svg)](/wiki/Damage "Damage") [2 Fire](about:/wiki/Damage#Damage%5FTypes "Damage")                                                                           |
| Penetration       |                                                                                                                                                                                                  |
| Direct            | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Slight Angle      | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Large Angle       | [![](/images/Armor_AP4_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Heavy](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage")     |
| Extreme Angle     | [![](/images/Armor_AP0_Icon.png)](about:/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") [Unarmored](about(/wiki/Damage#Armor%5FPenetration%5F&%5FArmor%5FValues "Damage") |
| Demolition Force  | 10                                                                                                                                                                                               |
| Stagger Force     | 5                                                                                                                                                                                                |
| Push Force        | 5                                                                                                                                                                                                |`
};

function cleanText(text) {
  if (!text) return '';
  return text
    .replace(/\[.*?\]/g, '')
    .replace(/\*\*/g, '')
    .replace(/\*+/g, '')
    .replace(/`/g, '')
    .replace(/\s+/g, ' ')
    .trim();
}

function extractNumber(str) {
  if (!str) return '';
  const cleaned = str.replace(/[^0-9.\-]/g, '');
  return cleaned || '';
}

function parseMarkdownTables(md) {
  const tables = [];
  const lines = md.split('\n');
  let currentTable = [];
  let inTable = false;
  
  for (const line of lines) {
    const trimmed = line.trim();
    if (trimmed.startsWith('|') && trimmed.endsWith('|')) {
      if (!inTable) {
        inTable = true;
        currentTable = [];
      }
      currentTable.push(trimmed);
    } else {
      if (inTable && currentTable.length >= 2) {
        tables.push(currentTable);
      }
      inTable = false;
      currentTable = [];
    }
  }
  if (inTable && currentTable.length >= 2) {
    tables.push(currentTable);
  }
  
  return tables.map(table => {
    return table.map(row => {
      return row.split('|').map(cell => cell.trim()).filter(c => c.length > 0);
    });
  });
}

function extractPenetration(value) {
  if (!value) return '';
  const match = value.match(/\[(.*?)\]/);
  if (match) return match[1];
  return value.replace(/\[.*?\]/g, '').trim();
}

function parseWeaponData(md, weaponName, weaponType) {
  const result = {
    name: weaponName,
    fireRate: '',
    recoil: '',
    horizontalRecoil: '',
    verticalRecoil: '',
    spread: '',
    sway: '',
    ergonomics: '',
    magazineSize: '',
    reserveMagazines: '',
    startingMags: '',
    magsFromSupply: '',
    magsFromAmmoBox: '',
    projectileMass: '',
    projectileVelocity: '',
    dragFactor: '',
    gravityFactor: '',
    damage: '',
    armorDamage: '',
    directPenetration: '',
    slightAnglePenetration: '',
    largeAnglePenetration: '',
    extremeAnglePenetration: '',
    demolitionsForce: '',
    staggerForce: '',
    pushForce: '',
  };

  const tables = parseMarkdownTables(md);
  
  if (tables.length === 0) return result;

  const mainTable = tables[0];
  for (const row of mainTable) {
    if (row.length < 2) continue;
    let label = row[0].toLowerCase().replace(/\s+/g, ' ').trim();
    let value = cleanText(row[1]);

    if (label === 'fire rate') {
      result.fireRate = extractNumber(value);
    } else if (label === 'beam fire rate') {
      result.fireRate = extractNumber(value);
    } else if (label === 'recoil') {
      result.recoil = extractNumber(value);
    } else if (label === 'horizontal recoil') {
      result.horizontalRecoil = extractNumber(value);
    } else if (label === 'vertical recoil') {
      result.verticalRecoil = extractNumber(value);
    } else if (label === 'spread') {
      result.spread = value;
    } else if (label === 'sway') {
      result.sway = extractNumber(value);
    } else if (label === 'ergonomics') {
      result.ergonomics = extractNumber(value);
    } else if (label === 'capacity') {
      result.magazineSize = extractNumber(value);
    } else if (label === 'spare magazines' || label === 'spare rounds' || label === 'reserve magazines') {
      result.reserveMagazines = extractNumber(value);
    } else if (label === 'starting magazines' || label === 'starting rounds') {
      result.startingMags = extractNumber(value);
    } else if (label === 'mags from supply' || label === 'rounds from supply' || label === 'supply box refill') {
      result.magsFromSupply = extractNumber(value);
    } else if (label === 'mags from ammo box' || label === 'rounds from ammo box' || label === 'ammo box refill') {
      result.magsFromAmmoBox = extractNumber(value);
    } else if (label === 'projectile mass' || label === 'mass') {
      result.projectileMass = extractNumber(value);
    } else if (label === 'initial velocity' || label === 'projectile velocity') {
      result.projectileVelocity = extractNumber(value);
    } else if (label === 'drag factor') {
      result.dragFactor = value;
    } else if (label === 'gravity factor') {
      result.gravityFactor = value;
    }
  }

  for (let i = 1; i < tables.length; i++) {
    const table = tables[i];
    const headerRow = table[0] || [];
    const headerText = headerRow.join(' ').toLowerCase();
    
    if (headerText.includes('damage') || headerText.includes('standard') || headerText.includes('beam') || headerText.includes('spray') || headerText.includes('projectile')) {
      for (const row of table) {
        if (row.length < 2) continue;
        let label = row[0].toLowerCase().replace(/\s+/g, ' ').trim();
        let value = row[1] ? cleanText(row[1]) : '';

        if (label === 'standard') {
          result.damage = extractNumber(value);
        } else if (label === 'vs. durable' || label === 'vs durable') {
          result.armorDamage = extractNumber(value);
        } else if (label === 'direct') {
          result.directPenetration = extractPenetration(value);
        } else if (label === 'slight angle') {
          result.slightAnglePenetration = extractPenetration(value);
        } else if (label === 'large angle') {
          result.largeAnglePenetration = extractPenetration(value);
        } else if (label === 'extreme angle') {
          result.extremeAnglePenetration = extractPenetration(value);
        } else if (label === 'demolition force') {
          result.demolitionsForce = extractNumber(value);
        } else if (label === 'stagger force') {
          result.staggerForce = extractNumber(value);
        } else if (label === 'push force') {
          result.pushForce = extractNumber(value);
        }
      }
    }
  }

  if (weaponType === 'melee') {
    result.recoil = '0';
  }
  if (weaponType === 'laser') {
    result.fireRate = result.fireRate || '0';
  }

  return result;
}

const weaponConfigs = [
  { key: 'CQC-19_Stun_Lance', name: 'CQC-19 Stun Lance', type: 'melee' },
  { key: 'CQC-30_Stun_Baton', name: 'CQC-30 Stun Baton', type: 'melee' },
  { key: 'CQC-5_Combat_Hatchet', name: 'CQC-5 Combat Hatchet', type: 'melee' },
  { key: 'CQC-73_Entrenchment_Tool', name: 'CQC-73 Entrenchment Tool', type: 'melee' },
  { key: 'CQC-42_Machete', name: 'CQC-42 Machete', type: 'melee' },
  { key: 'P-11_Stim_Pistol', name: 'P-11 Stim Pistol', type: 'pistol' },
  { key: 'P-72_Crisper', name: 'P-72 Crisper', type: 'flamethrower' },
  { key: 'LAS-7_Dagger', name: 'LAS-7 Dagger', type: 'laser' },
  { key: 'FLAM-40_Flamethrower', name: 'FLAM-40 Flamethrower', type: 'flamethrower' },
  { key: 'LAS-98_Laser_Cannon', name: 'LAS-98 Laser Cannon', type: 'laser' },
  { key: 'ARC-3_Arc_Thrower', name: 'ARC-3 Arc Thrower', type: 'arc' },
  { key: 'CQC-72_Entrenchment_Tool', name: 'CQC-72 Entrenchment Tool', type: 'melee' },
  { key: 'TX-41_Sterilizer', name: 'TX-41 Sterilizer', type: 'flamethrower' },
  { key: 'MS-11_Solo_Silo', name: 'MS-11 Solo Silo', type: 'explosive' },
  { key: 'CQC-9_Defoliation_Tool', name: 'CQC-9 Defoliation Tool', type: 'melee' },
  { key: 'B/MD_C4_Pack', name: 'B/MD C4 Pack', type: 'explosive' },
  { key: 'CQC-20_Breaching_Hammer', name: 'CQC-20 Breaching Hammer', type: 'melee' },
  { key: 'B/FLAM-80_Cremator', name: 'B/FLAM-80 Cremator', type: 'flamethrower' },
  { key: 'LAS-5_Scythe', name: 'LAS-5 Scythe', type: 'laser' },
  { key: 'FLAM-66_Torcher', name: 'FLAM-66 Torcher', type: 'flamethrower' },
];

const results = weaponConfigs.map(config => {
  const md = markdownPages[config.key];
  if (!md) {
    console.log(`Missing markdown for ${config.name}`);
    return { name: config.name, error: 'No markdown data' };
  }
  return parseWeaponData(md, config.name, config.type);
});

const outputPath = 'scripts/_data_secondary_support.json';
fs.writeFileSync(outputPath, JSON.stringify(results, null, 2), 'utf-8');
console.log(`Saved ${results.length} weapons to ${outputPath}`);

results.forEach(r => {
  console.log(`${r.name}: fireRate=${r.fireRate || 'N/A'}, recoil=${r.recoil || 'N/A'}, damage=${r.damage || 'N/A'}, pen=${r.directPenetration || 'N/A'}`);
});