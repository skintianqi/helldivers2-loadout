const { readJsonFile, writeJsonFile } = require('../src/utils/fileHelper');
const { getStatsFilePath } = require('../src/utils/paths');

const boosterDetails = {
  "Hellpod Space Optimization": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Hellpod_Space_Optimization",
    procurement: {
      warbondPage: 3,
      medals: 15
    },
    effectValue: "100% ammo, grenades, and stims on deployment and reinforcement",
    detailedDescription: "All Helldivers come out of their Hellpod (initial deployment or reinforcement) fully stocked with Ammo, Grenades, and Stims. Depending on equipped armor passives, max equipment capacity varies. Increases to maximum carry capacities like Med-Kit and Engineering Kit do not influence the booster — Helldivers always get 100% of what they can carry.",
    tacticalInfo: [
      "Effect lasts throughout the mission, making all deployments and reinforcements fully stocked",
      "Currently the only booster that can be active without a Helldiver equipping it when operating on the same planet as the Democracy Space Station during the Orbital Blockade Tactical Action"
    ],
    interactions: [
      "GP-20 Ultimatum is affected by this booster",
      "Does not interact with increased carry capacity from armor passives"
    ],
    changeHistory: [
      { patch: "N/A", description: "GP-20 Ultimatum is now affected by the Hellpod Optimization booster" },
      { patch: "N/A", description: "GP-20 Ultimatum is no longer influenced by the Hellpod Optimization Booster" },
      { patch: "N/A", description: "Fix: Fixed issue where Hellpod Space Optimization made ammo go above capacity" }
    ]
  },
  "Vitality Enhancement": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Vitality_Enhancement",
    procurement: {
      warbondPage: 4,
      medals: 20
    },
    effectValue: "10% damage reduction from all sources",
    detailedDescription: "Provides minor damage reduction from all sources for all Helldivers. Reduces damage taken by 10%, allowing more effective health and reducing occurrence of limb injuries. Vitality Booster acts as a 90% damage factor multiplier.",
    tacticalInfo: [
      "Good booster for any mission type as increased resistance allows staying in the fight longer",
      "Works well in defensive missions where squad needs to hunker down",
      "When combined with Dead Sprint, health drain caused by running is reduced from approximately 3.6% to ~1%",
      "When using LAS-17 Double-Edge Sickle, self-damage is decreased by a flat amount",
      "When combined with Inflammable, prevents weapon self-damage until 51% heat is reached",
      "When combined with Advanced Filtration and Heavy Armor, Helldiver becomes virtually immune to lingering Gas damage"
    ],
    statistics: {
      vitalityBoosterFactor: "90% (multiplier on all damage taken)",
      damageReduction: "10%",
      armorDamageModifiers: {
        head: "135% (was 150%)",
        chest: "90% of base armor factor",
        explosion: "50% of base (half damage reduction from explosions)"
      }
    },
    changeHistory: [
      { patch: "N/A", description: "No change history recorded" }
    ]
  },
  "UAV Recon Booster": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/UAV_Recon_Booster",
    procurement: {
      warbondPage: 6,
      medals: 40
    },
    effectValue: "~50% increase in effective radar range",
    detailedDescription: "Increases all Helldivers' effective radar range by approximately 50%, giving greater scanning range shown on the mini-map. Scans are not visible to fellow squadmates, so coordination is essential.",
    tacticalInfo: [
      "Suited for Stealth tactics where Helldiver is trying to avoid detection",
      "Further supplemented by using the Scout Armor Passive",
      "When using Scout or Unflinching armor passives, radar blips produced by markers are affected by this booster",
      "Will NOT work in missions with the Atmospheric Spores operation modifier"
    ],
    changeHistory: []
  },
  "Stamina Enhancement": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Stamina_Enhancement",
    procurement: {
      warbondPage: 7,
      medals: 75
    },
    effectValue: "+22.5% max stamina, +40% stamina regeneration",
    detailedDescription: "Increases all Helldivers' max stamina by 22.5% and stamina regen by 40%, allowing longer sprinting times and more physically-taxing movements. Stamina Regen is calculated based on the raw Armor Rating stat (before factoring in passives like Extra Padding).",
    tacticalInfo: [
      "Ideal for traversing larger maps",
      "In some Biomes, helpful to bring Muscle Enhancement Booster in addition for traversing adverse terrain",
      "Planets affected by Intense Heat reduce max Stamina by half — this booster helps mitigate this",
      "Especially useful in Blitz: Search and Destroy missions where speed is necessary",
      "Alternative: LIFT-850 Jump Pack or TD-220 Bastion MK XVI can meet similar needs"
    ],
    staminaStats: {
      baseValues: {
        "50": 125,
        "64": 118,
        "70": 115,
        "79": 111,
        "100": 100,
        "129": 71,
        "150": 50
      },
      withEnhancement: {
        "50": 175,
        "64": 165.2,
        "70": 161,
        "79": 155.4,
        "100": 140,
        "129": 99.4,
        "150": 70
      }
    },
    changeHistory: []
  },
  "Muscle Enhancement": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Muscle_Enhancement",
    procurement: {
      warbondPage: 9,
      medals: 70
    },
    effectValue: "+40% bonus to terrain traversal (reduces slow effects)",
    detailedDescription: "Allows Helldivers to traverse difficult terrain with ease. Reduces the slow effect when traversing through various terrain conditions. Also reduces the strength of the slow effect induced by Acid status. DOES NOT provide benefits for sand (without weather), incline surfaces, vaulting/climbing, or tremors.",
    tacticalInfo: [
      "Reduces slow from: Sandstorms, Blizzards, Water, Snow, Mud, Foliage, Barbed Wire",
      "Reduces slow from Acid-based melee/ranged attacks, acid explosions, and Bug Mines",
      "Does NOT benefit: Sand (terrain without weather), Incline Surfaces, Vaulting/Climbing, Tremors"
    ],
    changeHistory: [
      { patch: "N/A", description: "Increased the bonus gained by the Muscle Enhancement Booster by 40%" }
    ]
  },
  "Increased Reinforcement Budget": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Increased_Reinforcement_Budget",
    procurement: {
      warbondPage: 10,
      medals: 150
    },
    effectValue: "+1 reinforcement per Helldiver (5→6 if solo)",
    detailedDescription: "Increases initial reinforcements by 1 per Helldiver (from 5 to 6 if solo). Additional reinforcements will not be added when hotjoining players with no reinforcements available. Effects persist if the player that picked the booster disconnects or is kicked.",
    tacticalInfo: [
      "Additional reinforcements not added when hotjoining",
      "Effects persist through disconnection or kick"
    ],
    changeHistory: []
  },
  "Flexible Reinforcement Budget": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Flexible_Reinforcement_Budget",
    procurement: {
      warbondPage: 3,
      medals: 75
    },
    effectValue: "25% reduction in reinforcement cooldown (2:00 → 1:30)",
    detailedDescription: "Reduces new reinforcement timer after depletion by 25%, reducing the 2:00 reinforcement cooldown to 1:30. Effect only activates when there are no more reinforcements readily available.",
    tacticalInfo: [
      "Marginally useful in full teams — niche use for solo divers who only receive five total reinforcements",
      "Increased bonus by 150% in a patch"
    ],
    changeHistory: [
      { patch: "N/A", description: "Increased the bonus gained by the Flexible Reinforcement Budget Booster by 150%" }
    ]
  },
  "Localization Confusion": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Localization_Confusion",
    procurement: {
      warbondPage: 1,
      medals: 18
    },
    effectValue: "~15% increase in encounter cooldown timer (increases time between enemy encounters)",
    detailedDescription: "Increases the time between the call for spawned enemy encounters/reinforcements (Bug Breaches, Incoming Dropships). The internal encounter timer threshold is increased by ~15%. On Difficulty 9 as solo: 2:30 → 2:52.5 (adds ~22.5 seconds). DOES NOT affect spawn mechanics or patrol spawning rate.",
    tacticalInfo: [
      "DOES NOT affect the spawn mechanics or rate of enemy patrol spawning",
      "DOES NOT delay time for reinforcements to arrive once an encounter occurs",
      "DOES NOT reduce amount of reinforcements that respond to the call",
      "An 'encounter' (reinforcement call) = bot drop, bug breach, or incoming Illuminate ships",
      "Internal timer ranges from 2-5 minutes depending on difficulty"
    ],
    statistics: {
      difficulty9Solo: {
        withoutBooster: "2 minutes 30 seconds (encounter cooldown)",
        withBooster: "2 minutes 52.5 seconds (encounter cooldown)",
        increase: "~22.5 seconds"
      }
    },
    changeHistory: [
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Expert Extraction Pilot": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Expert_Extraction_Pilot",
    procurement: {
      warbondPage: 2,
      medals: 55
    },
    effectValue: "30% faster extraction shuttle arrival (2:00 → 1:24)",
    detailedDescription: "Lowers the time it takes for the Extraction Shuttle to reach the Extraction Zone by 30%. Reduces a 2:00 minute call-in time to 1:24. If Complex Stratagem Plotting is active, Pelican-1 arrival time reduced from 3:00 to 2:06. Does not affect missions where Extraction Shuttle is immediately called in after mission completion.",
    tacticalInfo: [
      "Useful for the 'Gone in 360 seconds!' achievement",
      "Increased bonus by 100% in a patch"
    ],
    changeHistory: [
      { patch: "Change", description: "Increased the bonus gained by the Expert Extraction Pilot Booster by 100%" },
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Motivational Shocks": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Motivational_Shocks",
    procurement: {
      warbondPage: 1,
      medals: 15
    },
    effectValue: "Stun Medium reduced by ~2.5 sec; other stuns reduced by half; Tremors slow reduced by 25%; Ice Plant slow reduced by 25%",
    detailedDescription: "Allows all Helldivers to recover faster after being slowed by an attack. Reduces mobility debuff from certain attacks. Does NOT mitigate 'area effects' such as Orbital EMS Strike clouds. Note: May not work on acid slow effects (potential bug).",
    tacticalInfo: [
      "Stun Medium effect from G-23 Stun and CQC-30 Stun Baton reduced by ~2.5 seconds",
      "All other stun effects reduced by half (except Orbital EMS Strike clouds)",
      "Tremors slow effect reduced by 25% (10 sec → 7.5 sec)",
      "Ice Plant slow effect reduced by 25% (~5 sec → ~3.77 sec)",
      "Known bug: May not affect acid slow duration despite description"
    ],
    knownIssues: [
      "The booster doesn't make you recover faster from slowed effect caused by acid — may be a bug according to Arrowhead support team"
    ],
    changeHistory: [
      { patch: "Fix", description: "Motivational Shocks Booster no longer applies to enemies" },
      { patch: "Change", description: "Increased the bonus gained by the Motivational Shock Booster by 100%" },
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Experimental Infusion": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Experimental_Infusion",
    procurement: {
      warbondPage: 3,
      medals: 80
    },
    effectValue: "+10% movement speed, +10% damage reduction from Stims; +25% aiming reticle sway",
    detailedDescription: "In addition to restoring health, Stims temporarily increase movement speed by 10% and provide an additional 10% resistance against damage. Causes trembling in form of a 25% increase in aiming reticle sway. Has different heightened visual effects including green 'stim haze' and increased vibrancy/saturation of some colors.",
    tacticalInfo: [
      "Trade-off: increased aim sway from the stim effect",
      "Visual effects include green 'stim haze' and increased color vibrancy"
    ],
    statistics: {
      movementSpeedBonus: "+10%",
      damageReductionBonus: "+10%",
      aimSwayIncrease: "+25%"
    },
    changeHistory: [
      { patch: "Fixes", description: "Reduced the intensity of the Experimental Infusion booster visual effect" },
      { patch: "Fixes", description: "Fixed missing description from Experimental Infusion booster" },
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Firebomb Hellpods": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Firebomb_Hellpods",
    procurement: {
      warbondPage: 3,
      medals: 60
    },
    effectValue: "Fire damage on Hellpod impact with detailed AoE",
    detailedDescription: "Lines all Hellpods with volatile incendiaries that detonate upon impact, igniting any units in vicinity of the drop site. Affects every Hellpod deployed by the squad. Caution must be taken to prevent friendly fire, especially during initial deployments.",
    tacticalInfo: [
      "Not recommended for smaller mission areas like Evacuate High-Value Assets where space is limited",
      "All sentries are deployed using Hellpods — deploying them close proximity results in destruction",
      "Notify fellow squadmates to adjust throws to prevent accidental friendly fire"
    ],
    statistics: {
      areaOfEffect: {
        innerRadius: "2 m",
        outerRadius: "4 m",
        shockwaveRadius: "4 m"
      },
      damage: {
        element: "Fire",
        innerRadius: "200 Fire",
        innerDurable: "200 Fire",
        outerRadius: "199 - 0",
        outerDurable: "199 - 0"
      },
      penetration: {
        direct: "Anti-Tank VI (AP10)"
      },
      aoeEffect: {
        status: "Fire",
        statusStrength: "100"
      },
      demolitionForce: "20",
      staggerForce: "15",
      pushForce: "40"
    },
    changeHistory: [
      { patch: "Changes", description: "Now affects the Hellpods default explosion as well" },
      { patch: "Changes", description: "Stagger strength decreased from 80 to 15 to prevent ragdolling players" },
      { patch: "Changes", description: "Demolition strength decreased from 40 to 20" },
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Dead Sprint": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Dead_Sprint",
    procurement: {
      warbondPage: 1,
      medals: 35
    },
    effectValue: "~3.6% health drain per second (or ~1% with Vitality Enhancement); stops at 5% HP",
    detailedDescription: "Allows Helldivers to keep sprinting even when out of stamina, draining health instead. When used outside of combat, saves time and potential Stims. In active conflict, allows kiting enemies without stopping.",
    tacticalInfo: [
      "Drains approximately 3.6% health per second spent sprinting",
      "With Vitality Enhancement: ~1% health drain per second",
      "Allows 25 seconds of continuous sprinting once out of stamina",
      "With Vitality Enhancement: 120 seconds of total sprint once out of stamina",
      "Stops once health reaches 5% — cannot kill Helldivers even at 1 HP",
      "Won't activate when below 5% health threshold"
    ],
    statistics: {
      healthDrainPerSecond: "~3.6%",
      healthDrainWithVitality: "~1%",
      maxSprintWithoutStamina: "25 seconds",
      maxSprintWithoutStaminaWithVitality: "120 seconds",
      stopThreshold: "5% health"
    },
    changeHistory: [
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Armed Resupply Pods": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Armed_Resupply_Pods",
    procurement: {
      warbondPage: 2,
      medals: 55
    },
    effectValue: "AR-23P Liberator Penetrator mounted on resupply pods; 640 rpm, 140 capacity",
    detailedDescription: "Mounts a modified AR-23P Liberator Penetrator to all resupply pods, allowing them to double as automatic turrets. Similar to sentry stratagems, the gun targets and shoots at any non-Helldiver hostiles within 30 meters. Lasts until out of bullets or pod is demolished.",
    tacticalInfo: [
      "Targets non-Helldiver hostiles within 30 meters",
      "Gun lasts until ran out of bullets or pod is demolished"
    ],
    statistics: {
      fireRate: "640 rpm",
      capacity: "140",
      projectile: {
        mass: "4.5 g",
        initialVelocity: "1000 m/s",
        dragFactor: "30%",
        gravityFactor: "100%",
        penetrationSlowdown: "25%"
      },
      damage: {
        standard: "65 Damage",
        vsDurable: "15 Damage"
      },
      penetration: {
        direct: "AP3 Medium",
        slightAngle: "AP3 Medium",
        largeAngle: "AP3 Medium",
        extremeAngle: "AP0 Unarmored I"
      },
      demolitionForce: "10",
      staggerForce: "10",
      pushForce: "10"
    },
    changeHistory: [
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Sample Extricator": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Sample_Extricator",
    procurement: {
      warbondPage: 3,
      medals: 65
    },
    effectValue: "Large enemies have chance to drop Samples on death; capped at 10 per mission",
    detailedDescription: "Large enemies now have a chance of dropping common samples upon death. The amount varies, but is capped at 10 drops per mission. Allows Helldiver-squad to obtain more common samples than the maximum spawning number.",
    tacticalInfo: [
      "Not viable for missions without samples (e.g., Evacuate High-Value Assets)",
      "Beneficial for farming Super Destroyer upgrades",
      "Beneficial for Sample Major Orders — extra 10 samples can mean 3-mission operation yields same as 4"
    ],
    changeHistory: [
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Sample Scanner": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Sample_Scanner",
    procurement: {
      warbondPage: 3,
      medals: 65
    },
    effectValue: "15% chance to receive twice the Samples on pickup; affects all rarities",
    detailedDescription: "Gives a 15% chance to receive twice the Samples on sample pick up. Affects all sample rarities. Allows Helldiver-squad to obtain more samples than the maximum spawning number.",
    tacticalInfo: [
      "Not viable for missions without samples (e.g., Evacuate High-Value Assets)",
      "Beneficial for farming Super Destroyer upgrades",
      "Beneficial for Sample Major Orders"
    ],
    statistics: {
      doubleChance: "15%",
      affectedRarities: "All sample rarities"
    },
    changeHistory: [
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Stun Pods": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Stun_Pods",
    procurement: {
      warbondPage: 2,
      medals: 55
    },
    effectValue: "Arc damage and Stun Massive status on Hellpod impact",
    detailedDescription: "Exposes Hellpod wiring upon surface contact, stunning any units in the vicinity of the drop site. Affects all Hellpods (manned or unmanned). Upon contact with surface, a small explosion occurs.",
    tacticalInfo: [],
    statistics: {
      areaOfEffect: {
        innerRadius: "2 m",
        outerRadius: "4 m",
        shockwaveRadius: "4 m"
      },
      damage: {
        element: "Arc",
        innerRadius: "50 Arc",
        innerDurable: "50 Arc",
        outerRadius: "49 - 0",
        outerDurable: "49 - 0"
      },
      penetration: {
        direct: "Anti-Tank VI (AP10)"
      },
      aoeEffect: {
        status: "Stun Massive",
        statusStrength: "100"
      },
      demolitionForce: "40",
      staggerForce: "50",
      pushForce: "0"
    },
    changeHistory: [
      { patch: "Changes", description: "Increased stagger strength from 10 to 50" },
      { patch: "Changes", description: "Decreased push force from 20 to 0" },
      { patch: "Changes", description: "Now affects the Hellpods default explosion as well" },
      { patch: "Changes", description: "Stagger strength decreased from 80 to 15; Demolition strength decreased from 40 to 20" },
      { patch: "Addition", description: "Added to the game" }
    ]
  },
  "Concealed Insertion": {
    wikiUrl: "https://helldivers.wiki.gg/wiki/Concealed_Insertion",
    procurement: {
      warbondPage: 3,
      medals: 40
    },
    effectValue: "Smoke screen on Hellpod impact; enemies can only see within 10m",
    detailedDescription: "Equips Hellpods to deploy smokescreens on impact, obscuring Helldiver deployment. All Hellpods (manned or unmanned) emit smoke on impact. When in smoke, enemies can only see you if less than 10m away.",
    tacticalInfo: [
      "Useful when reinforcing close by enemies — player has time to escape before being spotted",
      "Helps protect Helldiver while using mission stratagems (Hellbombs, resupplies, saluting flags)",
      "Extraction beacon is also temporarily obscured by smoke",
      "Nearby enemies are alerted to any stratagem — concealment helps when grabbing support weapons"
    ],
    statistics: {
      enemyVisibilityInSmoke: "10m (minimum view distance)"
    },
    changeHistory: [
      { patch: "Addition", description: "Added to the game" }
    ]
  }
};

function supplementBoosters() {
  const data = readJsonFile(getStatsFilePath('booster-强化.json'));
  if (!data) {
    console.error('无法读取 booster-强化.json');
    return;
  }

  let updatedCount = 0;
  
  data.boosters = data.boosters.map(booster => {
    const details = boosterDetails[booster.name];
    if (details) {
      updatedCount++;
      return {
        ...booster,
        wikiUrl: details.wikiUrl,
        procurement: details.procurement,
        effectValue: details.effectValue,
        detailedDescription: details.detailedDescription,
        tacticalInfo: details.tacticalInfo || [],
        statistics: details.statistics || {},
        interactions: details.interactions || [],
        knownIssues: details.knownIssues || [],
        changeHistory: details.changeHistory || []
      };
    }
    return booster;
  });

  writeJsonFile(getStatsFilePath('booster-强化.json'), data);
  console.log(`✅ 强化道具详细数据补充完成，共更新 ${updatedCount} 个强化道具`);
  
  return data;
}

supplementBoosters();
