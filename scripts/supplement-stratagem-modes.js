/**
 * 补充战备多重模式与隐藏信息
 * 基于Helldivers Wiki详细数据，为战备添加：
 * - weaponModes: 武器多重模式（如AC-8的APHET/Flak，RS-422的Safe/Unsafe）
 * - attackPhases: 攻击阶段（如Eagle 500kg的三阶段爆炸）
 * - projectile: 弹体详细信息
 * - explosion: 爆炸详细信息
 * - shrapnel: 破片信息
 * - statusEffects: 状态效果
 * - targetingAlgorithm: 目标选择算法
 * - hiddenMechanics: 隐藏机制
 * - shipModuleEffects: 舰船模块影响
 * - historicalChanges: 历史改动
 */
const fs = require('fs');
const path = require('path');

const stratagemData = require('../stats/stratagem-战备.json');

const supplementDetails = {
  // ============================================================
  // 一、支援武器 - 多重模式与隐藏信息
  // ============================================================

  "AC-8 Autocannon": {
    weaponModes: {
      APHET: {
        name: "APHET (Armor-Piercing High-Explosive Tracer)",
        nameZh: "APHET 标准模式（穿甲高爆曳光弹）",
        projectileMass: "120 g",
        muzzleVelocity: "820 m/s",
        drag: "30%",
        directDamage: "325",
        durableDamage: "260",
        penetration: "AP4 Heavy",
        explosionInnerRadius: "2 m",
        explosionOuterRadius: "4 m",
        shockwaveRadius: "5.5 m",
        explosionInnerDamage: "150",
        explosionPenetration: "AP3 Medium",
        demolition: "30",
        stagger: "30",
        push: "20",
        explosionDemolition: "30",
        explosionStagger: "40",
        explosionPush: "40",
        description: "Standard armor-piercing high-explosive tracer round for engaging armored targets."
      },
      Flak: {
        name: "Flak (Proximity-triggered Shrapnel)",
        nameZh: "Flak 防空/群体模式（近炸破片）",
        projectileMass: "130 g",
        muzzleVelocity: "820 m/s",
        drag: "30%",
        projectileLifetime: "0.9 sec (self-destruct)",
        directDamage: "150",
        durableDamage: "150",
        penetration: "AP2 Light",
        explosionInnerRadius: "2 m",
        explosionOuterRadius: "7 m",
        shockwaveRadius: "8 m",
        explosionInnerDamage: "190",
        explosionPenetration: "AP3 Medium",
        shrapnelCount: "30",
        shrapnelDamage: "110",
        shrapnelDurableDamage: "35",
        demolition: "20",
        stagger: "30",
        push: "30",
        description: "Proximity-triggered shrapnel round for anti-aircraft and anti-group use. Has range safety to prevent close detonation."
      }
    },
    hiddenMechanics: [
      "Built-in 10-round magazine, backpack-fed with 5-round clips; single clip reloads in 2 seconds, full empty reload ~5 seconds",
      "Flak mode has range safety (proximity fuse won't trigger too close to user), but shrapnel can still harm",
      "Flak mode self-destructs after 0.9 seconds lifetime",
      "Toggle between APHET and Flak modes with weapon switch key"
    ],
    shipModuleEffects: [
      "Streamlined Request Process: -10% cooldown",
      "Superior Packing Methodology: Supply boxes refill to full",
      "Payroll Management System: -10% reload time",
      "Morale Augmentation: -5% cooldown",
      "Streamlined Launch Process: Instant deployment (7.75s → 4.75s)"
    ]
  },

  "MG-43 Machine Gun": {
    weaponModes: {
      rateOfFire: {
        name: "3-Rate Fire Selector",
        nameZh: "三档射速切换",
        modes: [
          { rate: "630 rpm", dps: "945", label: "Low" },
          { rate: "760 rpm", dps: "1140.3", label: "Medium (Default)" },
          { rate: "900 rpm", dps: "1350", label: "High" }
        ]
      }
    },
    projectile: {
      type: "8x60mm FMJ",
      mass: "11 g",
      muzzleVelocity: "820 m/s",
      drag: "30%",
      standardDamage: "90",
      durableDamage: "23",
      penetration: "AP3 Medium (drops to AP1 at extreme angles)",
      demolition: "10",
      stagger: "20",
      push: "12"
    },
    hiddenMechanics: [
      "Staged reload: can be interrupted and resumed; empty reload is 0.7s longer than partial reload",
      "Reload time corrected from 5s to 4.5s in patch 1.001.201",
      "No overheat system - purely magazine-fed"
    ]
  },

  "M-105 Stalwart": {
    weaponModes: {
      rateOfFire: {
        name: "3-Rate Fire Selector",
        nameZh: "三档射速切换",
        modes: [
          { rate: "700 rpm", dps: "1050", label: "Low" },
          { rate: "850 rpm", dps: "1275", label: "Medium (Default)" },
          { rate: "1150 rpm", dps: "1725", label: "High" }
        ]
      }
    },
    projectile: {
      type: "5.5x50mm FMJ",
      mass: "4.5 g",
      muzzleVelocity: "900 m/s",
      standardDamage: "90",
      durableDamage: "22",
      penetration: "AP2 Light (main weakness - only light penetration)",
      demolition: "10",
      stagger: "15",
      push: "10"
    },
    hiddenMechanics: [
      "Can reload while moving (unlike MG-43)",
      "Equipped with underbarrel flashlight (useful at night/Hive World underground)",
      "Light penetration is its main weakness despite high fire rate"
    ]
  },

  "LAS-98 Laser Cannon": {
    heatSystem: {
      overheatThreshold: "100 °C",
      warmupTime: "0.5 sec",
      heatPerSecond: "8 °C/sec",
      coolPerSecCold: "7.5 (Intense Cold)",
      coolPerSecStandard: "5 (Standard)",
      coolPerSecHot: "3.8 (Hot)",
      cooldownAfterOverheat: "Requires reload (heat sink replacement)",
      fullCooldownTime: "15 seconds (standard environment)"
    },
    projectile: {
      type: "Laser Beam",
      fireRate: "60 rpm",
      beamRange: "1000 m",
      standardDamage: "350",
      durableDamage: "200",
      penetration: "AP4 Heavy (all angles)",
      demolition: "20",
      stagger: "0",
      push: "0"
    },
    statusEffects: {
      fire: {
        duration: "3 sec",
        damagePerSec: "100 Fire",
        penetration: "AP4 Heavy (AP0 at extreme angles)",
        statusStrength: "1.5"
      }
    },
    hiddenMechanics: [
      "Weapon emits buzzing warning at 75% heat",
      "Heat sink auto-cools even when switched to other weapons (effectively infinite ammo)",
      "Sustained beam exposure ignites targets",
      "Zero recoil (recoil: 0)"
    ]
  },

  "LAS-99 Quasar Cannon": {
    weaponModes: {
      chargeMode: {
        name: "Charge-and-Release",
        nameZh: "充能释放模式",
        chargeTime: "3 sec (full charge)",
        heatPerShot: "100 °C (one shot overheats)",
        overheatThreshold: "100 °C",
        coolPerSecCold: "8 (Intense Cold)",
        coolPerSecStandard: "6.7 (Standard)",
        coolPerSecHot: "5.7 (Hot)",
        cooldownAfterOverheat: "15 sec (weather-dependent)",
        nominalFireRate: "~3.34 rpm"
      }
    },
    projectile: {
      type: "Energy Bolt",
      muzzleVelocity: "1300 m/s",
      drag: "0%",
      gravity: "0% (not affected by gravity)",
      standardDamage: "2000",
      durableDamage: "2000",
      penetration: "AP6 Anti-Tank II (drops to AP3 Medium at extreme angles)",
      explosionInnerRadius: "1.5 m",
      explosionOuterRadius: "3 m",
      shockwaveRadius: "6 m",
      explosionInnerDamage: "150",
      explosionPenetration: "AP3 Medium",
      demolition: "30",
      stagger: "50",
      push: "40"
    },
    hiddenMechanics: [
      "Player movement speed significantly reduced during charge",
      "Releasing trigger mid-charge resets charge completely",
      "After firing, immediately overheats - no reload needed, infinite ammo",
      "Cooldown continues regardless of carry state (held/backpack/on ground)",
      "Intense Cold planets: -2.5s cooldown; Hot planets: +2.5s cooldown",
      "Does NOT benefit from Donation Access License, Superior Packing Methodology, or Payroll Management System (no ammo)"
    ]
  },

  "ARC-3 Arc Thrower": {
    weaponModes: {
      chainAttack: {
        name: "Chain Lightning Attack",
        nameZh: "链式闪电攻击",
        arcRange: "55 m",
        arcVelocity: "300 m/s",
        defaultChainCount: "1 (no upgrades)",
        upgradedChainCount: "3 (with Circuit Expansion)",
        chainDamageFalloff: "1 / (1 + Max Chain Count)",
        falloffNoUpgrade: "100% → 50%",
        falloffWithCircuitExpansion: "100% → 75% → 50% → 25%",
        chainTargetMaxAngle: "60 degrees",
        initialArcLaunchAngle: "3 degrees",
        chainTargetRange: "55 m from previous target (resets each jump)",
        initialArcSpaceRequired: "1 cubic meter (fences/walls interrupt)"
      }
    },
    chargeMechanics: {
      chargeTime: "1 sec (fixed)",
      chargeSchedule: "1.00s/1.10s/1.20s all at 1.00x damage (no damage growth)",
      speedMultRange: "0.70 - 1.40",
      damageMultRange: "1.00 - 1.00"
    },
    projectile: {
      type: "Arc Lightning",
      standardDamage: "250",
      durableDamage: "100",
      penetration: "AP7 Anti-Tank III (AP0 at extreme angles)",
      demolition: "20",
      stagger: "35",
      push: "10"
    },
    statusEffects: {
      stun: {
        type: "Stun Small",
        duration: "1.5 sec",
        statusStrength: "8"
      }
    },
    hiddenMechanics: [
      "Circuit Expansion ship module is unique to Arc Thrower (+2 chain jumps)",
      "Fixed 1-second charge time (previous bug fixed)",
      "No damage growth during charge - damage is constant",
      "Walls and fences interrupt arc paths",
      "Infinite ammo, no reload needed"
    ],
    shipModuleEffects: [
      "Circuit Expansion (unique): +2 chain jumps",
      "Streamlined Request Process: -10% cooldown",
      "Morale Augmentation: -5% cooldown",
      "Streamlined Launch Process: Instant deployment"
    ]
  },

  "FLAM-40 Flamethrower": {
    attackPhases: {
      range: "20 m (first-person measurement)",
      aoeWidth: "10 m横向",
      pilotLightAutoOff: "~12 sec unused (visual warning 2 sec before)",
      pilotLightIgnition: "Does not consume ammo"
    },
    statusEffects: {
      fire: {
        type: "Fire",
        duration: "3 sec",
        statusStrength: "2",
        damagePerSec: "100 Fire",
        penetration: "AP4 Heavy (AP0 at extreme angles)"
      },
      firePanic: {
        type: "Fire_Panic",
        duration: "1 sec",
        statusStrength: "3"
      },
      flamerSlowed: {
        type: "FlamerSlowed",
        duration: "0.5 sec",
        statusStrength: "1"
      }
    },
    projectile: {
      type: "Flame Jet",
      directDamage: "2 Fire (standard/durable)",
      penetration: "AP4 Heavy",
      demolition: "10",
      stagger: "5",
      push: "5"
    },
    hiddenMechanics: [
      "Shooting at ground creates persistent fire pool (can self-harm)",
      "Backward diving causes legs to pass through flame path → self-ignite",
      "Flame deals damage continuously along path (longitudinal targets take more)",
      "Reload time is constant regardless of remaining fuel",
      "Known bug [1.001.100]: collision detection issues cause lower effective DPS",
      "Three independent status effects applied simultaneously (Fire, Fire_Panic, FlamerSlowed)"
    ],
    shipModuleEffects: [
      "Enhanced Combustion (unique): +25% fire damage",
      "Donation Access License: Full ammo on deployment",
      "Superior Packing Methodology: Full ammo from supply boxes",
      "Payroll Management System: -10% reload time"
    ]
  },

  "RS-422 Railgun": {
    weaponModes: {
      Safe: {
        name: "Safe Mode",
        nameZh: "安全模式",
        maxChargeHold: "60% (can hold indefinitely)",
        description: "Safe charge level, release to fire. No self-detonation risk.",
        penetration: "AP5 Anti-Tank I",
        chargeSchedule: [
          { time: "0.45 sec", damageMultiplier: "1.00x" },
          { time: "0.50 sec", damageMultiplier: "1.03x" }
        ],
        speedMultRange: "0.70 - 1.00",
        distanceMultRange: "0.70 - 1.40",
        damageMultRange: "1.00 - 1.00"
      },
      Unsafe: {
        name: "Unsafe Mode",
        nameZh: "不安全模式",
        maxOvercharge: "+150% damage (2.5x at 90% charge)",
        description: "Can overcharge beyond safe limits for massive damage. Overcharge to 100% causes weapon explosion.",
        penetration: "AP5 Anti-Tank I",
        chargeSchedule: [
          { time: "0.45 sec", damageMultiplier: "1.00x" },
          { time: "0.50 sec", damageMultiplier: "1.03x" },
          { time: "2.50 sec (90%)", damageMultiplier: "2.50x", note: "Standard 600→1500, Durable 225→562.5" },
          { time: "3.00 sec (100%)", note: "Weapon explodes, lethal to user (Fortified armor halves damage)" }
        ],
        speedMultRange: "0.70 - 1.00",
        distanceMultRange: "0.70 - 1.40",
        damageMultRange: "1.00 - 2.50"
      }
    },
    projectile: {
      type: "Railgun Slug",
      mass: "50 g",
      muzzleVelocity: "2000 m/s",
      lifetime: "5 sec",
      penetrationSlowdown: "0% (does not slow down, can penetrate multiple targets)",
      standardDamage: "600",
      durableDamage: "225",
      penetration: "AP5 Anti-Tank I",
      overchargeExplosion: {
        innerRadius: "0.4 m",
        outerRadius: "2 m",
        shockwaveRadius: "3 m",
        innerDamage: "300",
        penetration: "AP3 Medium"
      },
      demolition: "10",
      stagger: "35",
      push: "15"
    },
    hiddenMechanics: [
      "Movement speed greatly reduced while holding charge",
      "Unsafe mode at 100% charge (3 sec) causes weapon explosion - lethal to user",
      "Fortified armor passive halves self-detonation damage (can survive)",
      "Penetration Slowdown 0% - projectile does not slow when penetrating targets",
      "Historical nerf: penetration was AP12, now reduced to AP4 Heavy (Safe Mode)",
      "Overcharge no longer increases penetration class"
    ]
  },

  // ============================================================
  // 二、Eagle系列 - 多重模式与攻击阶段
  // ============================================================

  "Eagle 500kg Bomb": {
    attackPhases: {
      phaseA: {
        name: "Bomb Body Direct Impact (500kg BOMB P)",
        nameZh: "弹体直接伤害",
        projectileMass: "500 g",
        muzzleVelocity: "500 m/s",
        drag: "50%",
        gravity: "100%",
        penetrationSlowdown: "25%",
        directDamage: "2000 (standard/durable)",
        penetration: "AP7 Anti-Tank III (all angles)",
        demolition: "50",
        stagger: "20",
        push: "15"
      },
      phaseB: {
        name: "Main Explosion (500kg BOMB P E)",
        nameZh: "主爆炸",
        innerRadius: "10 m",
        outerRadius: "25 m",
        shockwaveRadius: "35 m",
        innerDamage: "1500 Explosion",
        outerDamage: "1499 → 0 (linear falloff)",
        penetration: "AP6 Anti-Tank II",
        demolition: "50",
        stagger: "100",
        push: "40"
      },
      phaseC: {
        name: "Impact Explosion (500kg BOMB P IE)",
        nameZh: "撞击爆炸",
        innerRadius: "1 m",
        outerRadius: "3 m",
        shockwaveRadius: "6 m",
        innerDamage: "100 Explosion",
        outerDamage: "99 → 0",
        penetration: "AP3 Medium",
        demolition: "40",
        stagger: "10",
        push: "40"
      }
    },
    hiddenMechanics: [
      "Bomb embeds in ground before exploding (delayed dual explosion)",
      "Historical change: inner radius 6.7m→10m, outer 20m→25m, shockwave 30m→35m",
      "Historical change: bomb body damage 1400→2000, explosion damage 1200→1500",
      "Bug fixed: impact explosion (IE) was not triggering, now fixed",
      "If only Eagle 500kg equipped, Liquid-Ventilated Cockpit has no effect before Expanded Weapons Bay (base 1 use)",
      "XXL Weapons Bay has no effect on single-bomb stratagems"
    ]
  },

  "Eagle Airstrike": {
    attackPhases: {
      bombSequence: {
        name: "6-Bomb Carpet Run",
        nameZh: "6枚炸弹地毯轰炸",
        bombCount: "6 (7 with XXL Weapons Bay)",
        dropPattern: "Linear, perpendicular to throw direction",
        directionAlgorithm: "Based on beacon landing point and player initial throw position; beacon bounce uses final landing point"
      },
      perBomb: {
        name: "Single Bomb (100kg + Eagle Bomb 100kg)",
        projectileMass: "100 g",
        muzzleVelocity: "500 m/s",
        drag: "50%",
        gravity: "100%",
        directDamage: "1500 (standard/durable)",
        penetration: "AP7 Anti-Tank III",
        explosionInnerRadius: "5 m",
        explosionOuterRadius: "10 m",
        shockwaveRadius: "14 m",
        explosionInnerDamage: "800 Explosion",
        explosionOuterDamage: "799 → 0 (linear falloff)",
        explosionPenetration: "AP5 Anti-Tank I",
        demolition: "40",
        stagger: "50",
        push: "40"
      }
    },
    hiddenMechanics: [
      "XXL Weapons Bay: +1 bomb (6 → 7)",
      "Bomb direction is perpendicular to player's throw direction",
      "Beacon bounce recalculates direction based on final landing point"
    ]
  },

  "Eagle Cluster Bomb": {
    attackPhases: {
      phaseA: {
        name: "Cluster Bomb Body (100KG CLUSTER BOMB P)",
        nameZh: "母弹弹体",
        projectileMass: "100 g",
        muzzleVelocity: "300 m/s",
        drag: "50%",
        gravity: "100%",
        lifetime: "0.35 sec (airburst timer)",
        directDamage: "1500",
        penetration: "AP7 Anti-Tank III"
      },
      phaseB: {
        name: "Airburst (100KG CLUSTER BOMB P E)",
        nameZh: "母弹空爆",
        innerRadius: "1 m",
        outerRadius: "2 m",
        shockwaveRadius: "10 m",
        shrapnelCount: "8",
        shrapnelType: "CLUSTER BOMB P4",
        innerDamage: "350 Explosion",
        outerDamage: "349 → 0",
        penetration: "AP3 Medium"
      },
      phaseC: {
        name: "Bomblet Body (CLUSTER BOMB P4)",
        nameZh: "子弹药弹体",
        projectileMass: "50 g",
        muzzleVelocity: "30 m/s (low speed)",
        drag: "50%",
        gravity: "100%",
        directDamage: "20 standard / 2 durable (very low)",
        penetration: "AP0 Unarmored I"
      },
      phaseD: {
        name: "Bomblet Explosion (CLUSTER BOMB P4 IE)",
        nameZh: "子弹药爆炸",
        innerRadius: "3 m",
        outerRadius: "6 m",
        shockwaveRadius: "8 m",
        innerDamage: "350 Explosion",
        outerDamage: "349 → 0",
        penetration: "AP3 Medium"
      }
    },
    hiddenMechanics: [
      "Each cluster bomb releases 8 bomblets in airburst",
      "Default 8 cluster bombs × 8 bomblets = 64 total bomblets (no upgrades)",
      "XXL Weapons Bay: +1 cluster bomb → +8 bomblets",
      "Cluster bomb body does not hit targets (airbursts to release bomblets)",
      "Cannot destroy buildings"
    ]
  },

  "Eagle Strafing Run": {
    attackPhases: {
      firingMode: {
        name: "Strafing Run (23mm HE Cannon)",
        nameZh: "扫射模式（23mm高爆机炮）",
        fireRate: "4000 rpm",
        magazineCapacity: "2000",
        roundsPerUse: "100 (25 HE + 75 standard)",
        maxRange: "50 m (from beacon)",
        spreadHorizontal: "10.00",
        spreadVertical: "10.00",
        recoil: "0",
        sway: "1",
        ergonomics: "65"
      },
      projectile: {
        name: "23mm HE CANNON P",
        mass: "400 g",
        muzzleVelocity: "1050 m/s",
        drag: "30%",
        gravity: "100%",
        directDamage: "350 standard / 200 durable",
        penetration: "AP5 Anti-Tank I (AP4 at large angles, AP0 at extreme)",
        demolition: "30",
        stagger: "35",
        push: "3"
      },
      explosion: {
        name: "23mm HE CANNON P IE",
        innerRadius: "2.5 m",
        outerRadius: "5 m",
        shockwaveRadius: "6.5 m",
        innerDamage: "350 Explosion",
        outerDamage: "349 → 0",
        penetration: "AP3 Medium",
        demolition: "30",
        stagger: "35",
        push: "5"
      }
    },
    hiddenMechanics: [
      "Does not alert/enrage enemies until first shot fires (unique among offensive stratagems)",
      "Fastest deployment of all Eagle stratagems (2.4s call-in)",
      "Modeled after A-10 Warthog's GAU-8 Avenger cannon",
      "Historical: high fire rate + 1 HE per 5 rounds caused performance issues, later adjusted"
    ]
  },

  "Eagle Napalm Airstrike": {
    attackPhases: {
      phaseA: {
        name: "Napalm Bomb Body (NAPALM BOMB P)",
        nameZh: "凝固汽油弹体",
        projectileMass: "100 g",
        muzzleVelocity: "500 m/s",
        drag: "50%",
        gravity: "100%",
        directDamage: "1500",
        penetration: "AP7 Anti-Tank III"
      },
      phaseB: {
        name: "Napalm Explosion (NAPALM BOMB P IE)",
        nameZh: "凝固汽油爆炸",
        innerRadius: "1.6 m",
        outerRadius: "8 m",
        shockwaveRadius: "10 m",
        innerDamage: "250 Explosion",
        outerDamage: "249 → 0",
        penetration: "AP3 Medium",
        appliesStatus: "Fire (strength 100) + BurningHeavy (strength 50)"
      },
      phaseC: {
        name: "BurningHeavy Status",
        nameZh: "重型燃烧状态",
        duration: "1 sec",
        damage: "200 Fire (standard/durable)",
        penetration: "AP4 Heavy"
      },
      phaseD: {
        name: "Fire Status",
        nameZh: "普通火焰状态",
        duration: "3 sec",
        damage: "100 Fire (standard/durable)",
        penetration: "AP4 Heavy"
      }
    },
    hiddenMechanics: [
      "Enhanced Combustion (Bridge module): +25% fire damage",
      "XXL Weapons Bay: +1 bomb",
      "Bombs cannot destroy buildings except Automaton Fabricators and Bug Holes"
    ]
  },

  "Eagle 110mm Rocket Pods": {
    attackPhases: {
      rocketSequence: {
        name: "6-Rocket Salvo (3 volleys × 2 rockets)",
        nameZh: "6枚火箭齐射（3次×2枚）",
        targetSelection: "Auto-locks largest target near beacon",
        note: "Automaton Fabricators count as large targets"
      },
      rocketBody: {
        name: "110mm STANDARD ROCKET P",
        mass: "3.3 kg",
        muzzleVelocity: "700 m/s",
        drag: "0%",
        gravity: "210% (significant drop!)",
        penetrationSlowdown: "25%",
        directDamage: "600 (standard/durable)",
        penetration: "AP7 Anti-Tank III",
        demolition: "30",
        stagger: "30",
        push: "10"
      },
      rocketExplosion: {
        name: "110mm STANDARD ROCKET P IE",
        innerRadius: "1.6 m",
        outerRadius: "5 m",
        shockwaveRadius: "8 m",
        innerDamage: "300 Explosion",
        outerDamage: "299 → 0",
        penetration: "AP4 Heavy",
        demolition: "30",
        stagger: "30",
        push: "10"
      }
    },
    hiddenMechanics: [
      "In-game display shows 0s call-in, actual is ~3s + ~1s rocket travel time",
      "NOT affected by XXL Weapons Bay (not a multi-bomb drop pattern)",
      "NOT listed for Advanced Crew Training",
      "Rocket gravity is 210% - significant bullet drop",
      "Eagle-1 treats Fabricators as large targets for remote destruction"
    ]
  },

  "Eagle Smoke Strike": {
    attackPhases: {
      bombBody: {
        name: "Smoke Bomb Body (100KG BOMB P1)",
        nameZh: "烟雾弹弹体",
        projectileMass: "100 g",
        muzzleVelocity: "500 m/s",
        drag: "50%",
        gravity: "100%",
        directDamage: "1500 (still has damage!)",
        penetration: "AP7 Anti-Tank III",
        demolition: "40",
        stagger: "20",
        push: "15"
      },
      smokeExplosion: {
        name: "Smoke Explosion (100KG BOMB P1 IE)",
        nameZh: "烟雾爆炸",
        innerRadius: "8 m",
        outerRadius: "8 m (same - no falloff)",
        shockwaveRadius: "0 m (no shockwave)",
        aoeDuration: "30 sec (smoke lasts 30 seconds)",
        explosionDamage: "0 (no explosion damage)"
      }
    },
    hiddenMechanics: [
      "Smoke bomb direct hit can destroy Automaton Fabricators and Bug Holes",
      "Smoke bomb body can damage/kill Helldivers if direct hit",
      "XXL Weapons Bay: +1 smoke bomb"
    ]
  },

  "Eagle Rearm": {
    rearmTime: "150 seconds",
    rearmTimeWithPitCrewHazardPay: "120 seconds (-20%)",
    rearmTimeWithAdvancedCrewTraining: "108 seconds (additional -10%, only if Eagle still has ammo when recalled)",
    sharedPoolMechanics: [
      "All Eagle stratagems share the same Eagle-1 aircraft",
      "One Rearm refills ALL equipped Eagle stratagems simultaneously",
      "Auto-triggers when Eagle-1 is shot down or crashes",
      "Manual trigger when Eagle hasn't reached max capacity",
      "Eagle Rearm itself has INF uses and 0s cooldown"
    ]
  },

  // ============================================================
  // 三、轨道打击类 - 多重模式与隐藏信息
  // ============================================================

  "Orbital Precision Strike": {
    projectile: {
      type: "380mm HE CANNON ROUND P",
      mass: "30 kg",
      muzzleVelocity: "400 m/s",
      drag: "0%",
      gravity: "100%",
      directDamage: "4000 (standard/durable)",
      penetration: "AP8 Anti-Tank IV (AP7 at slight angles, AP6 at large angles)",
      demolition: "50",
      stagger: "50",
      push: "20"
    },
    explosion: {
      type: "380mm HE CANNON ROUND P IE",
      innerRadius: "4 m",
      outerRadius: "12 m",
      shockwaveRadius: "18 m",
      innerDamage: "1500 Explosion",
      outerDamage: "1499 → 0 (linear falloff)",
      penetration: "AP6 Anti-Tank II",
      demolition: "50",
      stagger: "70",
      push: "60"
    },
    targetingAlgorithm: {
      targeting: "Precisely aims at beacon landing point",
      note: "Beacon bounce causes complete miss; affected by Super Destroyer position",
      lineOfSight: "Can be blocked by cliffs/buildings/trees"
    },
    hiddenMechanics: [
      "Shares same 380mm shell type with 380mm HE Barrage, Walking Barrage, and SEAF Explosive",
      "4m inner radius kills any non-heavy enemy instantly",
      "12m outer radius kills/heavily damages",
      "Can destroy all buildings except Hellbomb-exclusive targets (Automaton Fuel Reserves, Air Base Control Towers, Gunship Facilities, Orbital Cannons, Illuminate Monoliths)",
      "NOT affected by More Guns (only 1 shell)"
    ],
    shipModuleEffects: [
      "Exploding Shrapnel: Reduces explosion center damage falloff",
      "Zero-G Breech Loading: -10% cooldown",
      "High-Density Explosives: +10% explosion radius",
      "Targeting Software Upgrade: -1s call-in time",
      "Morale Augmentation: -5% cooldown"
    ]
  },

  "Orbital Gatling Barrage": {
    projectile: {
      type: "23mm HE CANNON P1/P2",
      mass: "400 g",
      muzzleVelocity: "1050 m/s",
      drag: "30%",
      directDamage: "350 standard / 200 durable",
      penetration: "AP5 Anti-Tank I",
      demolition: "30",
      stagger: "35",
      push: "3"
    },
    explosion: {
      type: "23mm HE CANNON P1 IE",
      innerRadius: "1.5 m",
      outerRadius: "4.5 m",
      shockwaveRadius: "6.5 m",
      innerDamage: "350 Explosion",
      outerDamage: "349 → 0",
      penetration: "AP3 Medium",
      demolition: "30",
      stagger: "35",
      push: "5"
    },
    hiddenMechanics: [
      "Fires ~240 rounds in 11 seconds (300 rounds in 14s with More Guns)",
      "Coverage radius ~20 meters",
      "Every 4th round is explosive (HE)",
      "Total of 60 rounds in 4 salvos"
    ]
  },

  "Orbital Gas Strike": {
    projectile: {
      type: "110mm GAS CANNON ROUND P",
      mass: "5 kg",
      muzzleVelocity: "400 m/s",
      directDamage: "300 (standard/durable)",
      penetration: "AP7 Anti-Tank III",
      demolition: "50",
      stagger: "60",
      push: "15"
    },
    explosion: {
      type: "Gas Explosion IE",
      innerRadius: "1 m",
      outerRadius: "15 m",
      shockwaveRadius: "20 m",
      aoeDuration: "15 sec",
      innerDamage: "0 Gas",
      penetration: "AP6 Anti-Tank II",
      demolition: "50",
      stagger: "10",
      push: "40"
    },
    statusEffects: {
      gas: {
        type: "Gas",
        duration: "6 sec",
        damage: "25 Gas (standard/durable)",
        penetration: "AP6",
        statusStrength: "100"
      },
      gasConfusion: {
        type: "Gas Confusion",
        duration: "5 sec",
        statusStrength: "100"
      }
    },
    hiddenMechanics: [
      "Gas persists ~15 seconds (visual ~20 seconds)",
      "Advanced Filtration armor + Vitality Enhancement booster grants full immunity",
      "Post-patch: gas also slows confused enemies by 25%"
    ]
  },

  "Orbital 120mm HE Barrage": {
    projectile: {
      type: "120mm HE CANNON ROUND P1",
      mass: "5 kg",
      muzzleVelocity: "400 m/s",
      drag: "0%",
      gravity: "100%",
      directDamage: "3500 (standard/durable)",
      penetration: "AP7 Anti-Tank III (AP6 at large angles)",
      demolition: "50",
      stagger: "20",
      push: "20"
    },
    explosion: {
      type: "120mm HE CANNON ROUND P1 IE",
      innerRadius: "3.3 m",
      outerRadius: "10 m",
      shockwaveRadius: "11 m",
      innerDamage: "1200 Explosion",
      outerDamage: "1199 → 0",
      penetration: "AP5 Anti-Tank I",
      demolition: "50",
      stagger: "70",
      push: "40"
    },
    barragePattern: {
      shotsPerSalvo: "3",
      salvoCount: "5 (6 with More Guns)",
      totalShots: "15 (18 with More Guns)",
      intraSalvoInterval: "0.75 sec",
      interSalvoInterval: "2 sec",
      totalDuration: "~15.5 sec (19s upgraded)",
      bombardmentAreaSize: "27 m",
      minSafeDistance: "50 m"
    },
    shipModuleEffects: [
      "More Guns: +1 salvo",
      "Atmospheric Monitoring: -15% spread",
      "High-Density Explosives: +10% explosion radius",
      "Exploding Shrapnel: Reduced center damage falloff"
    ]
  },

  "Orbital 380mm HE Barrage": {
    projectile: {
      type: "380mm HE CANNON ROUND P1",
      mass: "30 kg",
      muzzleVelocity: "400 m/s",
      drag: "0%",
      gravity: "100%",
      directDamage: "4000 (standard/durable)",
      penetration: "AP8 Anti-Tank IV (AP7 slight angles, AP6 large angles)",
      demolition: "50",
      stagger: "50",
      push: "20"
    },
    explosion: {
      type: "380mm HE CANNON ROUND P1 IE",
      innerRadius: "4 m",
      outerRadius: "12 m",
      shockwaveRadius: "18 m",
      innerDamage: "1500 Explosion",
      outerDamage: "1499 → 0",
      penetration: "AP6 Anti-Tank II",
      demolition: "50",
      stagger: "70",
      push: "60"
    },
    barragePattern: {
      shotsPerSalvo: "3",
      salvoCount: "5 (6 with More Guns)",
      totalShots: "15 (18 with More Guns)",
      intraSalvoInterval: "1 sec",
      interSalvoInterval: "2.5 sec",
      bombardmentAreaSize: "36 m",
      minSafeDistance: "60+ m"
    },
    hiddenMechanics: [
      "Uses same shell type as Orbital Precision Strike and Walking Barrage",
      "Equivalent to 15-18 Precision Strikes",
      "Despite name '380mm', actual in-game caliber is 406mm",
      "Can one-shot kill Hulks, Tanks, Cannon Turrets, Chargers"
    ]
  },

  "Orbital Walking Barrage": {
    projectile: {
      type: "380mm HE CANNON ROUND P1 (same as 380mm Barrage and OPS)",
      mass: "30 kg",
      muzzleVelocity: "400 m/s",
      directDamage: "4000",
      penetration: "AP8 Anti-Tank IV"
    },
    explosion: {
      innerRadius: "4 m",
      outerRadius: "12 m",
      shockwaveRadius: "18 m",
      innerDamage: "1500",
      penetration: "AP6 Anti-Tank II"
    },
    barragePattern: {
      shotsPerSalvo: "3",
      salvoCount: "5 (6 with More Guns)",
      totalShots: "15 (18 with More Guns)",
      intraSalvoInterval: "1 sec",
      interSalvoInterval: "3 sec",
      totalDuration: "27 sec (32s upgraded)",
      bombardmentAreaSize: "25 m",
      forwardDisplacementPerSalvo: "~25 m",
      finalSalvoDistance: "~100 m from first (125m upgraded)",
      walkDirection: "Same as throw direction (first shot at beacon, then away from player)"
    },
    hiddenMechanics: [
      "Walking direction matches throw direction",
      "First shot lands at beacon position, subsequent salvos advance forward",
      "Not ideal for defense (later salvos land behind approaching enemies)",
      "Players can advance to first salvo position after 2 salvos"
    ]
  },

  "Orbital Laser": {
    attackPhases: {
      laserPhase: {
        name: "Main Laser (ORBITAL LASER_DPS)",
        nameZh: "主激光",
        duration: "25 sec",
        searchRange: "50 m",
        movementSpeed: "10 m/s",
        damage: "600 (standard/durable, as DPS)",
        penetration: "AP6 Anti-Tank II (AP0 at extreme angles)",
        statusApplied: "Fire (strength 2)",
        demolition: "50",
        stagger: "30",
        push: "30"
      },
      fireStatus: {
        name: "Fire Status (Ground Burning)",
        nameZh: "火焰状态（地面燃烧）",
        duration: "3 sec",
        damage: "100 Fire (standard/durable)",
        penetration: "AP4 Heavy"
      }
    },
    targetingAlgorithm: {
      priority: "Prioritizes most threatening nearby target",
      acquisition: "Must sweep in lazy arc to acquire new targets",
      terrainEffect: "Leaves burning terrain trail"
    },
    hiddenMechanics: [
      "Only orbital stratagem with limited uses (3 per mission)",
      "No longer attacks enemies in holes/burrows (fixed)",
      "Continues firing after mission timer ends if beacon lands before Destroyer leaves",
      "Can get stuck on destroyed targets (e.g., Bug Holes) preventing target switch",
      "Only affected by Zero-G Breech Loading and Bridge modules (not More Guns)"
    ]
  },

  "Orbital Railcannon Strike": {
    targetingAlgorithm: {
      targetAcquisitionRange: "~30 m radius from beacon",
      selectionAlgorithm: "Locks onto largest/most threatening target in range",
      targetingLaserDuration: "~1 sec",
      centerMassAiming: "Aims at target center mass",
      fallbackBehavior: "If no enemies in range, fires directly at beacon position",
      retargeting: "If initial target destroyed before firing, quickly locks onto next largest target",
      friendlyFireRisk: "Very low, but if new target is behind teammate, may hit teammate (rare)"
    },
    projectile: {
      type: "Inert Solid Slug (no explosive payload)",
      directDamage: "10000 (standard/durable, patch 1.006.300 from 7500)",
      penetration: "High (can one-shot most enemies)",
      note: "Very high velocity - nearly guaranteed hit"
    },
    targetPriorityList: {
      automata: ["Dropship", "Factory Strider", "Hulk", "Annihilator Tank", "Shredder Tank", "Cannon Tower"],
      terminids: ["Bile Titan", "Impaler", "Charger", "Brood Commander"],
      illuminate: ["Leviathan", "Harvester", "Illuminate Encampment"]
    },
    hiddenMechanics: [
      "Can one-shot kill everything except Factory Striders, War Striders, and Leviathans",
      "Factory Strider: cannot one-shot, but destroys top fusion cannon",
      "Bile Titan: must hit head for one-shot kill (angle-dependent)",
      "Inert slug has no explosive payload - limited effect on grouped small targets",
      "Safe to use near teammates (very low friendly fire risk)",
      "May miss very fast-moving targets (e.g., turning Dragon Roach)",
      "Performance impacted in Mega Cities (Super Destroyer repositioning)"
    ]
  },

  "Orbital Airburst Strike": {
    attackPhases: {
      phaseA: {
        name: "Airburst Round (110mm AIRBURST CANNON ROUND P)",
        nameZh: "空爆弹体",
        mass: "5 kg",
        muzzleVelocity: "400 m/s",
        lifetime: "0.95 sec (airburst timer)",
        directDamage: "300 (standard/durable)",
        penetration: "AP7 Anti-Tank III",
        demolition: "50",
        stagger: "60",
        push: "15"
      },
      phaseB: {
        name: "Airburst Explosion",
        nameZh: "空爆爆炸",
        innerRadius: "0.2 m",
        outerRadius: "0.5 m",
        shockwaveRadius: "4 m",
        shrapnelCount: "12",
        innerDamage: "350 Explosion",
        outerDamage: "349 → 0",
        penetration: "AP3 Medium",
        demolition: "30",
        stagger: "50",
        push: "40"
      },
      phaseC: {
        name: "Shrapnel (SHRAPNEL P1)",
        nameZh: "破片",
        mass: "2 g",
        muzzleVelocity: "300 m/s",
        drag: "50%",
        directDamage: "300 standard / 150 durable",
        penetration: "AP3 Medium",
        demolition: "10",
        stagger: "10",
        push: "20"
      },
      phaseD: {
        name: "Shrapnel Explosion (SHRAPNEL P1 IE)",
        nameZh: "破片爆炸",
        innerRadius: "3 m",
        outerRadius: "6 m",
        shockwaveRadius: "8 m",
        innerDamage: "350 Explosion",
        outerDamage: "349 → 0",
        penetration: "AP3 Medium",
        demolition: "30",
        stagger: "50",
        push: "40"
      }
    },
    barragePattern: {
      salvos: "4 airbursts",
      interSalvoInterval: "4 sec",
      totalDuration: "16 sec",
      aoeWidth: "~40 m (oval, due to Super Destroyer position)",
      minSafeDistance: "30 m",
      note: "Simplest stratagem code: Right-Right-Right (3 inputs)"
    }
  },

  "Orbital Napalm Barrage": {
    projectile: {
      type: "120mm HE CANNON ROUND P3",
      mass: "5 kg",
      muzzleVelocity: "400 m/s",
      directDamage: "500 (standard/durable)",
      penetration: "AP5 Anti-Tank I",
      demolition: "30",
      stagger: "20",
      push: "15"
    },
    explosion: {
      innerRadius: "3.3 m",
      outerRadius: "10 m",
      shockwaveRadius: "11 m",
      innerDamage: "350 Explosion",
      outerDamage: "349 → 0",
      penetration: "AP3 Medium",
      appliesStatus: "Fire (strength 100) + BurningHeavy (strength 50)",
      demolition: "30",
      stagger: "50",
      push: "40"
    },
    statusEffects: {
      burningHeavy: {
        duration: "1 sec",
        damage: "200 Fire",
        penetration: "AP4 Heavy"
      },
      fire: {
        duration: "3 sec",
        damage: "100 Fire",
        penetration: "AP4 Heavy"
      }
    },
    barragePattern: {
      shotsPerSalvo: "5",
      salvoCount: "5",
      totalShots: "25",
      bombardmentAreaSize: "25 m",
      minSafeDistance: "50 m (65 m recommended)"
    },
    hiddenMechanics: [
      "Cannot destroy Automaton Fabricators, Bulk Fabricators, or Grounded Warp Ships via AOE",
      "Enhanced Combustion module: +25% fire damage"
    ]
  },

  "Orbital Smoke Strike": {
    projectile: {
      type: "S P (Smoke Round)",
      mass: "5 kg",
      muzzleVelocity: "400 m/s",
      directDamage: "300 (standard/durable)",
      penetration: "AP7 Anti-Tank III",
      demolition: "50",
      stagger: "60",
      push: "15"
    },
    explosion: {
      type: "S P IE (Smoke)",
      innerRadius: "12 m",
      outerRadius: "12 m (same - no falloff)",
      shockwaveRadius: "0 m",
      aoeDuration: "30 sec (smoke duration)"
    },
    barragePattern: {
      salvos: "6 smoke rounds around beacon",
      smokeDirection: "Perpendicular to throw direction"
    },
    hiddenMechanics: [
      "Can destroy structures with demolition force 50 (Stratagem Jammers, Detector Towers, Bulk Fabricators, unshielded Grounded Warp Ships)"
    ]
  },

  // ============================================================
  // 四、载具 - 隐藏信息
  // ============================================================

  "M-102 Fast Recon Vehicle": {
    vehicleStats: {
      mainHealth: "2400",
      mainArmor: "AV3 Medium",
      stamina: "400 (40/s decay)",
      explosionResistance: "0%",
      fuelTank: "60 liters (rarely depletes in normal use)"
    },
    componentHealth: {
      hood: "150 HP / AV2 Light",
      hatches: "150 HP / AV2 Light (×3)",
      doors: "100 HP / AV2 Light (×3)",
      rearLeftDoor: "150 HP / AV2 Light (reinforced in patch)",
      tires: "350 HP / AV0 Unarmored I, 65% explosion resistance (×4)",
      rims: "10 HP / AV3 Medium (×4)",
      mirrors: "50 HP / AV2 Light (×2)",
      attachments: "10 HP / AV0 (×11)",
      mg206Hmg: "Indestructible (AV11)"
    },
    weaponDetails: {
      mg206: {
        type: "12.5mm BCHP",
        muzzleVelocity: "980 m/s",
        projectileMass: "52 g",
        magazineSize: "100",
        spareMagazines: "4",
        resupply: "Cannot be resupplied",
        standardDamage: "150",
        durableDamage: "35",
        penetration: "AP4 Heavy (AP0 at extreme angles)"
      }
    },
    hiddenMechanics: [
      "Gear system: R-N-D-1-2; 1st gear best maneuverability, D gear top speed, 2nd gear hybrid",
      "Manual shifting possible while moving",
      "Turn signals: 1=left, 3=right, 2=hazard lights (auto-cancel)",
      "All occupants (including driver) can use stim in vehicle",
      "Passengers can lean out to shoot, use stratagems, melee - but no ADS",
      "Collision demo force proportional to speed; light/medium enemies can be run over",
      "Heavy enemies (Charger/Harvester/Hulk) will block the FRV",
      "Historical: Main HP 2000→2400, door HP 100→150, tire HP 300→350, tire explosion resistance 0%→65%"
    ]
  },

  "TD-220 Bastion MK XVI": {
    vehicleStats: {
      mainHealth: "8000",
      mainArmor: "AV4 Heavy",
      stamina: "70000 (10000/s decay)",
      explosionResistance: "60%",
      topSpeed: "32 km/h forward, 18 km/h reverse, 4 km/h neutral steer"
    },
    weaponDetails: {
      mainGun: {
        type: "120mm HE",
        health: "100000 (AV-1 No Hitbox)",
        reloadTime: "5 sec (interrupted if gunner dismounts)",
        magazineSize: "31 (internal cargo)",
        muzzleVelocity: "400 m/s",
        projectileMass: "5 kg",
        directDamage: "3500",
        penetration: "AP8 Anti-Tank IV (second highest aimable penetration)",
        explosionInnerRadius: "3.3 m",
        explosionOuterRadius: "10 m",
        shockwaveRadius: "11 m",
        explosionInnerDamage: "750",
        explosionPenetration: "AP5 Anti-Tank I",
        demolition: "40 (can destroy Shrieker Nest, Command Bunkers)"
      },
      coaxialHmg: {
        type: "12.5mm BCHP",
        magazineSize: "2000",
        fireRate: "600 rpm",
        penetration: "AP4 Heavy",
        standardDamage: "150"
      }
    },
    componentHealth: {
      frontalSuperstructure: "250 HP / AV4 Heavy (×2)",
      superstructure: "250 HP / AV4 Heavy (×2)",
      rearSuperstructure: "250 HP / AV4 Heavy",
      stowageBins: "100 HP / AV2 Light (×6)",
      hullArmorFront: "250 HP / AV4 Heavy",
      frontalFenders: "250 HP / AV4 Heavy (×2)",
      rearFenders: "250 HP / AV4 Heavy (×2)",
      sideSkirts: "200 HP / AV4 Heavy (×8)",
      upperRear: "200 HP / AV4 Heavy (×2)",
      gunMantlet: "Uses Main HP"
    },
    hiddenMechanics: [
      "Gear system: 1st gear=20km/h high torque best climbing, 2nd gear=fastest neutral steer 6km/h, D gear=top speed 32km/h",
      "Weapon aim arc: ~40° (20° each side), driver must adjust hull",
      "Can one-shot Dropship/Warp Ship (hit fuselage)",
      "Reverse climbing better than forward (engine and center of gravity)",
      "Immune to Cremator fire damage; Maxigun bullets cannot penetrate",
      "Passengers cannot ADS; can use personal equipment/stratagems/stim",
      "Cargo: 31 main gun rounds + 2000 HMG rounds internally"
    ]
  },

  "M-103 Supply FRV": {
    vehicleStats: {
      mainHealth: "2400",
      mainArmor: "AV3 Medium",
      stamina: "400 (40/s decay)",
      explosionResistance: "0%",
      note: "Shares identical chassis, physics, and handling with M-102 FRV"
    },
    weaponDetails: {
      autoTurret: {
        type: "5.5x50mm PENETRATOR (AR-23P Liberator Penetrator)",
        magazineSize: "120",
        fireRate: "640 rpm",
        muzzleVelocity: "1000 m/s",
        projectileMass: "4.5 g",
        standardDamage: "65",
        durableDamage: "15",
        penetration: "AP3 Medium",
        demolition: "10",
        stagger: "10",
        push: "10"
      }
    },
    supplyMechanics: {
      supplyCharges: "8 (cannot be resupplied except by new Supply FRV)",
      chargeEquivalent: "Each charge equals standard Resupply stratagem",
      superiorPackingMethodology: "Not affected",
      resupplyMechanism: "Reload mechanism at right rear of vehicle - cannot reload from inside vehicle"
    },
    hiddenMechanics: [
      "Auto-turret activates regardless of driver presence",
      "Turret points upward when no enemies or ammo depleted",
      "Can reload at any ammo level (still costs 1 supply charge)",
      "Large supply box at rear blocks passenger firing angles",
      "Obtained via Basquine VIII Census Thunder campaign (issued to all participants)"
    ]
  },

  // ============================================================
  // 五、外骨骼 - 隐藏信息
  // ============================================================

  "EXO-45 Patriot Exosuit": {
    exosuitStats: {
      mainHealth: "1800",
      mainArmor: "AV4 Heavy",
      stamina: "2000 (400/s decay)",
      explosionResistance: "50%",
      uses: "3 per mission"
    },
    weaponDetails: {
      gatling: {
        type: "8x60mm FMJ P1",
        armHealth: "800 HP / AV3 Medium",
        fireRate: "1200 rpm",
        magazineSize: "1350",
        muzzleVelocity: "820 m/s",
        standardDamage: "90",
        durableDamage: "23",
        penetration: "AP3 Medium",
        demolition: "10",
        stagger: "20",
        push: "12"
      },
      rocketLauncher: {
        type: "70mm MISSILE",
        armHealth: "800 HP / AV3 Medium",
        fireRate: "90 rpm",
        magazineSize: "14 (14 tubes)",
        muzzleVelocity: "200 m/s (wiki) / 70 m/s (actual flight)",
        standardDamage: "1250",
        durableDamage: "1250",
        penetration: "AP6 Anti-Tank II (AP5 at large angles, AP0 extreme)",
        lifetime: "15 sec",
        penetrationSlowdown: "85%",
        explosionInnerRadius: "1 m",
        explosionOuterRadius: "2 m",
        shockwaveRadius: "4 m",
        explosionInnerDamage: "400",
        explosionPenetration: "AP3 Medium",
        demolition: "30",
        stagger: "40",
        push: "25"
      },
      stomp: {
        damage: "200",
        penetration: "AP4 Heavy (direct only)",
        demolition: "30",
        stagger: "20",
        push: "20"
      },
      deathExplosion: {
        innerRadius: "0.6 m",
        outerRadius: "7 m",
        shockwaveRadius: "10 m",
        damage: "200 Explosion",
        penetration: "AP3 Medium"
      }
    },
    componentHealth: {
      arms: "800 HP / AV3 Medium, 50% explosion resistance (×2)",
      cockpit: "400 HP / AV4 Heavy (×2)",
      rearCockpit: "400 HP / AV4 Heavy",
      hips: "400 HP / AV4 Heavy",
      legs: "550 HP / AV3 Medium (×2, broken legs don't fully immobilize)"
    },
    hiddenMechanics: [
      "Gatling has brief spin-up and spin-down time (can keep spinning between targets)",
      "Rockets have damage falloff - certain kill thresholds (Charger head) cannot be met at range",
      "Rockets no longer self-damage",
      "Can be staggered (strength 45, doesn't affect shooting)",
      "Acid attacks deal +50% damage",
      "SH-32 Shield Pack blocks front torso-above attacks only"
    ],
    killThresholds: {
      chargerHead: "1 rocket (Behemoth: 2)",
      bileTitanHead: "2 rockets",
      factoryStriderHead: "2 rockets or 3 to feet",
      impalerHead: "1 rocket (exposed)"
    }
  },

  "EXO-49 Emancipator Exosuit": {
    exosuitStats: {
      mainHealth: "1800",
      mainArmor: "AV4 Heavy",
      stamina: "2000 (400/s decay)",
      explosionResistance: "50%",
      uses: "3 per mission"
    },
    weaponDetails: {
      dualAutocannon: {
        type: "30mm APHE (actually 40mm in-game)",
        armHealth: "800 HP / AV3 Medium (shared pool, not split left/right)",
        fireRate: "175 rpm",
        magazineSize: "100 per arm",
        muzzleVelocity: "1021 m/s",
        projectileMass: "900 g",
        standardDamage: "300",
        durableDamage: "150",
        penetration: "AP5 Anti-Tank I (higher than AC-8 Autocannon)",
        explosionInnerRadius: "1.5 m",
        explosionOuterRadius: "4.5 m",
        shockwaveRadius: "6 m",
        explosionInnerDamage: "150",
        explosionPenetration: "AP3 Medium",
        demolition: "30",
        stagger: "30",
        push: "10"
      },
      stomp: {
        damage: "200",
        penetration: "AP4 Heavy"
      },
      deathExplosion: {
        innerRadius: "0.6 m",
        outerRadius: "7 m",
        shockwaveRadius: "10 m",
        damage: "200 Explosion"
      }
    },
    hiddenMechanics: [
      "Dual arms share health pool (unlike Patriot's split left/right)",
      "Cannot aim at low angles - struggles on downhill combat",
      "Single shot staggers Chargers (high stagger force)",
      "Can destroy Fabricators and Bulk Fabricators (no vent aiming needed, but ammo-intensive)",
      "30mm APHE nominal caliber is 30mm, but in-game is actually 40mm",
      "Best for clearing large Bug Nests, Mega Nests, and Warp Ships"
    ]
  },

  "EXO-51 Lumberer Exosuit": {
    exosuitStats: {
      mainHealth: "1800",
      mainArmor: "AV4 Heavy",
      stamina: "2000 (400/s decay)",
      explosionResistance: "50%",
      uses: "3 per mission",
      warbondExclusive: true
    },
    weaponDetails: {
      flamethrower: {
        type: "LUMBERER FLAMETHROWER S",
        armHealth: "800 HP / AV3 Medium",
        magazineSize: "500",
        directDamage: "3 Fire (standard/durable)",
        penetration: "AP4 Heavy (all angles including extreme)",
        statusEffects: [
          { type: "Fire", strength: 3, duration: "3 sec" },
          { type: "FlamerSlowed", strength: 2, duration: "0.5 sec" },
          { type: "Fire Panic", strength: 4, duration: "1 sec" }
        ],
        fireStatusDamage: "100 Fire/sec for 3 sec, AP4 Heavy"
      },
      antiTankCannon: {
        type: "75mm HEAT GRENADE P1",
        armHealth: "800 HP / AV3 Medium",
        fireRate: "30 rpm",
        magazineSize: "25",
        muzzleVelocity: "625 m/s",
        projectileMass: "6.5 kg",
        drag: "75%",
        standardDamage: "1300",
        durableDamage: "1300",
        penetration: "AP6 Anti-Tank II (AP3 Medium at extreme angles)",
        explosionInnerRadius: "3 m",
        explosionOuterRadius: "6 m",
        shockwaveRadius: "7 m",
        explosionInnerDamage: "150",
        explosionPenetration: "AP3 Medium",
        demolition: "30",
        stagger: "50",
        push: "25"
      },
      stomp: { damage: "200", penetration: "AP4 Heavy" },
      deathExplosion: { innerRadius: "0.6 m", outerRadius: "7 m", shockwaveRadius: "10 m", damage: "200" }
    },
    hiddenMechanics: [
      "Warbond exclusive (one of first Warbond-exclusive vehicles)",
      "Shares damage and capacity with A/FLAM-40 Flame Sentry and E/AT-12 Anti-Tank Emplacement (except AT cannon has fewer rounds)",
      "Can destroy all Factory Striders in melee (Intercept Convoy objective)",
      "Known issue: flamethrower particles didn't deal full damage (fixed, now damages within 3m)"
    ]
  },

  "EXO-55 Breakthrough Exosuit": {
    exosuitStats: {
      mainHealth: "1800",
      mainArmor: "AV4 Heavy",
      stamina: "2000 (400/s decay)",
      explosionResistance: "50%",
      uses: "3 per mission",
      warbondExclusive: true,
      uniqueReload: "Only exosuit requiring R-key manual reload"
    },
    weaponDetails: {
      flakCannon: {
        type: "Flak Cannon (Scatter Shells)",
        armHealth: "800 HP / AV3 Medium",
        fireRate: "180 rpm",
        magazineSize: "6",
        pelletsPerShot: "40",
        muzzleVelocity: "385 m/s",
        drag: "120%",
        perPelletDamage: "90 standard / 30 durable",
        penetration: "AP4 Heavy",
        totalDamage: "3600 (40 pellets × 90)",
        demolition: "20",
        stagger: "40",
        push: "30",
        reloadNote: "Must fully reload to fire again; melee attacks possible during reload"
      },
      shieldBash: {
        damage: "500 Melee",
        penetration: "AP4 Heavy (direct only)",
        demolition: "30-40 (can destroy colonial walls, demolition force 40 - mechanism unclear)",
        stagger: "45",
        push: "20",
        note: "Can parry Charger charge with precise timing"
      },
      stomp: { damage: "200", penetration: "AP4 Heavy" },
      deathExplosion: { innerRadius: "0.6 m", outerRadius: "7 m", shockwaveRadius: "10 m", damage: "200" }
    },
    componentHealth: {
      flakCannon: "800 HP / AV3 Medium",
      shieldArm: "800 HP / AV3 Medium",
      shield: "5000 HP / AV4 Heavy (highest HP component, independent, no Main HP inheritance)",
      cockpit: "400 HP / AV4 Heavy (×2)"
    },
    hiddenMechanics: [
      "Pellets easily over-penetrate light-armored targets (Fleshmobs), damaging enemies behind",
      "Known issue: shield collision box has gaps, arms can be damaged from front",
      "Only exosuit with manual R-key reload (others use belt-feed)",
      "Tactical role: close-to-medium range, use shield to approach then Flak Cannon to output",
      "2-3 Flak Cannon shots can kill Charger in melee"
    ]
  },

  // ============================================================
  // 六、背包类 - 隐藏信息
  // ============================================================

  "B-1 Supply Pack": {
    capacity: "4 supply boxes",
    mainHealth: "200",
    mainArmor: "AV2 Light",
    hiddenMechanics: [
      "Each box functions same as Resupply stratagem",
      "Does NOT benefit from Superior Packing Methodology",
      "Can only be refilled by Resupply stratagem boxes (1 box = 1 slot)",
      "Ground ammo/grenade/medpack boxes cannot refill the pack",
      "Refilling pack also refills wearer's other supplies normally"
    ]
  },

  "LIFT-850 Jump Pack": {
    rechargeTime: "15 seconds (patched from 20s)",
    jumpCount: "Single jump per charge",
    hiddenMechanics: [
      "Can jump over rocks, cliffs, small gaps",
      "Can aim-throw grenades and stratagems during jump, but cannot weapon ADS (can hip-fire)",
      "Can melee and use emotes in air",
      "Can grab waist-high edges (mantle) by pressing space during flight",
      "Audible at ~13m distance normally",
      "Feet First + Reduced Signature modules make it completely silent",
      "No longer takes fall damage (landing thrusters)",
      "Can aim and inject stims in air",
      "Jump velocity affected by Helldiver movement speed",
      "Slowed status greatly reduces jump speed"
    ]
  },

  "SH-20 Ballistic Shield Backpack": {
    mainHealth: "1000 (upgraded from 600)",
    mainArmor: "AV4 Heavy",
    durability: "70%",
    explosionDamageResistance: "0%",
    hiddenMechanics: [
      "Must equip one-handed weapon (CB-9 Exploding Crossbow, all SMGs except SMG-32 Reprimand, all sidearms)",
      "Shield auto-folds to back when using two-handed weapons or carrying two-handed items",
      "Shield still blocks bullets when on back or on ground",
      "Can block any enemy fire (Scout Strider, Shredder Tank, Hulk Scorcher, Factory Strider miniguns)",
      "Does NOT protect against fire and arc damage",
      "Protects against melee and Terminid bile (patch 1.002.101+)",
      "Extreme damage (Charger/Bile Titan stomps, Hulk Scorcher buzzsaw) destroys in 2 hits",
      "Can block Harvester lasers but will be quickly destroyed",
      "Can block flamethrower but NOT ground fire"
    ]
  },

  "SH-32 Shield Generator Pack": {
    shieldCapacity: "150 HP",
    shieldChargeDelayUnbroken: "12 sec (patched from 5s)",
    shieldChargeDelayBroken: "60 sec (patched from 7s)",
    shieldRegenRate: "150 HP/sec (patched from 30)",
    mainHealth: "200",
    mainArmor: "AV0 Unarmored I",
    hiddenMechanics: [
      "Shield absorbs all excess damage (126 or 1000 damage = 0 to player if shield holds)",
      "360° spherical protection",
      "Shield active grants immunity: slow weather (blizzard/sandstorm), acid rain, acid splash, environment plants, explosion shockwaves (partial), recoil, G-23 stun grenade stamina drain, stagger",
      "Does NOT protect: fire, gas damage, in-shield damage (thrown knives, large objects falling)",
      "Stratagem balls can stick to shield bubble",
      "Shield triggers mines",
      "Yellow bubble does NOT increase detection rate (good for stealth)",
      "Still active in vehicles and turrets",
      "Historical: charge delay 5s→12s (unbroken), 7s→60s (broken); regen 30→150 HP/sec"
    ]
  },

  "AX/AR-23 Guard Dog": {
    weaponDetails: {
      type: "5.5x50mm PENETRATOR (AR-23P Liberator Penetrator ammo)",
      fireRate: "660 rpm",
      magazineSize: "45",
      spareMagazines: "8",
      muzzleVelocity: "1000 m/s",
      projectileMass: "4.5 g",
      standardDamage: "65",
      durableDamage: "15",
      penetration: "AP3 Medium (AP0 at extreme angles)",
      recoil: "6.25 (H 2.5 / V 10)",
      spread: "↔[16.00] ↕[16.00]",
      ergonomics: "65"
    },
    hiddenMechanics: [
      "Target detection range: 30 meters",
      "Loses target lock after ~5 seconds, then switches to new target",
      "Vertical aim arc: ~45 degrees (cannot attack directly above/below)",
      "Repair time after being damaged: ~10 seconds",
      "Does NOT gain Scout armor passive (enemies detect it first)",
      "Manual recall drops current magazine and reloads new one"
    ]
  },

  "AX/LAS-5 Rover": {
    weaponDetails: {
      type: "LAS-5 Scythe (miniaturized)",
      ammoType: "Heat-based (not ammunition)",
      ammoCapacity: "100 seconds of sustained fire",
      beamRange: "1000 m",
      standardDamage: "200 Laser",
      durableDamage: "40 Laser",
      penetration: "AP2 Light",
      statusApplied: "Fire (strength 1)",
      recoil: "1 (H 1.5 / V 0.5)",
      spread: "↔[10.00] ↕[10.00]",
      ergonomics: "65"
    },
    heatSystem: {
      overheatThreshold: "200 °C",
      warmupTime: "0.2 sec",
      heatPerShot: "2 °C",
      coolPerSecCold: "75 (Intense Cold)",
      coolPerSecStandard: "50 (Standard)",
      coolPerSecHot: "37.5 (Hot)"
    },
    statusEffects: {
      fire: {
        duration: "3 sec",
        damage: "100 Fire/sec",
        penetration: "AP4 Heavy"
      }
    },
    hiddenMechanics: [
      "Damage output similar to LAS-7 Dagger but 2x structural damage",
      "Does not depend on ammunition (heat-based)",
      "Performs better on cold planets (faster cooling)",
      "Continuous beam tracks targets - may cause friendly fire",
      "30m engagement distance"
    ]
  },

  "B-100 Portable Hellbomb": {
    countdownTime: "10 sec (cannot be cancelled or detonated early)",
    explosion: {
      innerRadius: "17 m",
      outerRadius: "25 m",
      shockwaveRadius: "45 m",
      innerDamage: "10000 Explosion (standard/durable)",
      outerDamage: "9999 → 0",
      penetration: "AP10 Anti-Tank VI (highest class!)",
      demolition: "60",
      stagger: "50",
      push: "100"
    },
    hiddenMechanics: [
      "Explosion power same as standard NUX-223 Hellbomb",
      "17-25m instant death for most enemies",
      "Can destroy all structures with demolition force 60 or lower (currently all structures)",
      "Hive Lords are the only enemies that can survive at blast center",
      "Democracy Protects armor passive: 50% chance to survive when worn",
      "Free in Destroy Spore Lung mission (alternative stratagem code: ↓→↑↑↓)",
      "Unlocked via Servants of Freedom Premium Warbond page 3, 110 medals"
    ]
  },

  // ============================================================
  // 七、SEAF Artillery - 补充完整隐藏信息
  // ============================================================

  "SEAF Artillery": {
    projectile: {
      type: "SEAF Gun",
      mass: "70 kg",
      muzzleVelocity: "300 m/s",
      drag: "50%",
      gravity: "1000% (extreme drop!)",
      directDamage: "4000 (standard/durable)",
      penetration: "AP8 Anti-Tank IV (AP7 slight, AP6 large angles)",
      demolition: "50 (all shells)"
    },
    hiddenMechanics: [
      "Shell firing order = loading order (coordinate with team)",
      "Not affected by Stratagem Jammers or Ion Storms",
      "Usable after mission timer ends",
      "Impact angle always vertical (unlike orbital stratagems - not affected by Super Destroyer position)",
      "All shells have minimum demolition force 50 (can destroy most buildings; smoke/static/napalm need direct hit)",
      "Special trick: stand in front of shell → pick up while opening map → sprint to close map to throw shell far"
    ]
  },

  // ============================================================
  // 八、哨兵武器 - 隐藏信息
  // ============================================================

  "A/MG-43 Machine Gun Sentry": {
    sentryStats: {
      mainHealth: "400 (600 upgraded)",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "150 sec",
      fireRate: "630 rpm (UI shows 660)",
      recoil: "5.5 (H 10 / V 1)",
      spread: "↔[10.00] ↕[10.00]",
      ergonomics: "65",
      ammoCapacity: "175 (263 upgraded)"
    },
    targetingSystem: {
      detectionRange: "75 m (requires direct line of sight)",
      targetSelection: "Prioritizes small/medium enemies; attacks heavy armor only when no other targets",
      lockBehavior: "Continuously fires at current target until destroyed (may waste ammo on unpenetratable targets like Charger)",
      airTargeting: "Yes - can target airborne/flying units",
      horizontalTurnSpeed: "80",
      verticalTurnSpeed: "50",
      verticalLimit: "(-60°, +90°)",
      friendlyFireCheck: "No - fires even if Helldivers in crossfire"
    },
    projectile: {
      type: "8x60mm FULL METAL JACKET P1",
      mass: "11 g",
      muzzleVelocity: "820 m/s",
      drag: "30%",
      gravity: "100%",
      penetrationSlowdown: "25%",
      standardDamage: "90",
      durableDamage: "23",
      penetration: "AP3 Medium (AP1 Unarmored II at extreme angles)",
      demolition: "10",
      stagger: "20",
      push: "12"
    }
  },

  "A/G-16 Gatling Sentry": {
    sentryStats: {
      mainHealth: "400 (600 upgraded)",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "150 sec",
      fireRate: "1600 rpm",
      recoil: "3.25 (H 5 / V 1.5)",
      spread: "↔[10.00] ↕[10.00]",
      ergonomics: "65",
      ammoCapacity: "500 (750 upgraded)"
    },
    targetingSystem: {
      detectionRange: "75 m (requires direct line of sight)",
      targetSelection: "Prioritizes small/medium enemies",
      lockBehavior: "Spool up/down - does not stop firing when switching targets (high overkill risk)",
      horizontalTurnSpeed: "80",
      verticalTurnSpeed: "50",
      verticalLimit: "(-60°, +90°)",
      friendlyFireCheck: "No - explicitly does not check friendly units in line of fire"
    },
    projectile: {
      type: "8x60mm FULL METAL JACKET P1 (same as MG-43)",
      mass: "11 g",
      muzzleVelocity: "820 m/s",
      drag: "30%",
      gravity: "100%",
      standardDamage: "90",
      durableDamage: "23",
      penetration: "AP3 Medium",
      demolition: "10",
      stagger: "20",
      push: "12"
    },
    hiddenMechanics: [
      "153% higher RPM than MG-43, more than double DPS",
      "Spool up/down means continuous fire during target switching - high team kill risk",
      "High RPM causes most enemies to be overkilled, reducing effective lifespan",
      "Superior against Brood Commander / Berserker groups vs MG-43",
      "Enemy corpses can block line of sight"
    ]
  },

  "A/AC-8 Autocannon Sentry": {
    sentryStats: {
      mainHealth: "400 (600 upgraded)",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "150 sec",
      fireMode: "Burst (3-round)",
      fireRate: "160 rpm",
      recoil: "6.25 (H 2.5 / V 10)",
      spread: "↔[2.00] ↕[2.00]",
      ammoCapacity: "24 (36 upgraded)"
    },
    targetingSystem: {
      detectionRange: "75 m",
      minRange: "None (no minimum range, can self-destruct from close enemies)",
      targetSelection: "Prioritizes heavy armored enemies (opposite of MG-43/Gatling)",
      lockBehavior: "Cannot switch targets before initial target is killed (unlike Rocket Sentry)",
      horizontalTurnSpeed: "20 (slowest of all auto sentries)",
      verticalTurnSpeed: "20",
      verticalLimit: "(-60°, +70°) - smaller vertical range than others"
    },
    projectile: {
      type: "40mm APHE CANNON P",
      mass: "900 g",
      muzzleVelocity: "1021 m/s",
      drag: "30%",
      gravity: "100%",
      standardDamage: "450",
      durableDamage: "450",
      penetration: "AP5 Anti-Tank I (AP0 at extreme angles)",
      demolition: "30",
      stagger: "40",
      push: "10"
    },
    explosion: {
      innerRadius: "2 m",
      outerRadius: "6 m",
      shockwaveRadius: "8 m",
      innerDamage: "150 Explosion",
      outerDamage: "149 → 0",
      penetration: "AP3 Medium",
      demolition: "30",
      stagger: "30",
      push: "30"
    },
    hiddenMechanics: [
      "Unlike AC-8 Autocannon support weapon, sentry version does not ricochet and has higher penetration",
      "Stagger Force 40 - can stagger-lock Chargers/Hulks/Harvesters",
      "3-round burst fire mode",
      "Slowest turn speed of all auto sentries - vulnerable to swarm overwhelm",
      "Close-range explosions can self-destruct the sentry"
    ]
  },

  "A/M-12 Mortar Sentry": {
    sentryStats: {
      mainHealth: "400 (600 upgraded)",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "180 sec",
      fireMode: "Burst (4-round)",
      fireRate: "~32 RPM (actual 60 rpm)",
      recoil: "6.25 (H 2.5 / V 10)",
      spread: "↔[50.00] ↕[100.00]",
      ammoCapacity: "36 (48 upgraded)"
    },
    targetingSystem: {
      detectionRange: "125 m (with line of sight), ~50 m without",
      minRange: "15 m (practically 15-20m to avoid self-damage)",
      targetSelection: "Standard targeting",
      horizontalTurnSpeed: "55",
      verticalTurnSpeed: "55",
      verticalLimit: "(+35°, +89°) - upward only"
    },
    projectile: {
      type: "40mm HE MORTAR P",
      mass: "70 kg",
      muzzleVelocity: "100 m/s",
      drag: "25%",
      gravity: "600% (high arc trajectory)",
      standardDamage: "20",
      durableDamage: "2",
      penetration: "AP0 Unarmored I",
      demolition: "10",
      stagger: "30",
      push: "10"
    },
    explosion: {
      innerRadius: "3 m",
      outerRadius: "9 m",
      shockwaveRadius: "13 m",
      innerDamage: "400 Explosion",
      outerDamage: "399 → 0",
      penetration: "AP3 Medium",
      demolition: "30",
      stagger: "35",
      push: "40"
    },
    shrapnel: {
      type: "SHRAPNEL P",
      mass: "100 g",
      muzzleVelocity: "30 m/s",
      drag: "40%",
      gravity: "100%",
      standardDamage: "110",
      durableDamage: "35",
      penetration: "AP3 Medium (AP2 Light at large angles)"
    },
    hiddenMechanics: [
      "4-round burst with 15m scatter radius around target",
      "Average shell flight time: 3 seconds",
      "Cross-Platform Compatibility upgrade: prioritizes marked targets, bypasses line of sight, maintains 125m range",
      "Only 3 hits needed to kill Hulk via heat vent",
      "Cannot penetrate Factory Strider back (10000 HP, Armor 4)",
      "Minimum elevation 45° - parabolic trajectory"
    ]
  },

  "A/MLS-4X Rocket Sentry": {
    sentryStats: {
      mainHealth: "400 (600 upgraded)",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "150 sec",
      fireMode: "Auto",
      fireRate: "90 rpm",
      recoil: "6.25 (H 2.5 / V 10)",
      spread: "↔[5.00] ↕[15.00]",
      ammoCapacity: "32 (two 16-round pods, upgraded to 40)",
      tubeCount: "16"
    },
    targetingSystem: {
      detectionRange: "100 m (farthest direct-fire sentry)",
      minRange: "10 m (enemies within 10m prevent firing)",
      targetSelection: "Prioritizes heavy armored enemies",
      lockBehavior: "Can switch targets after lock-on (unlike Autocannon Sentry)",
      horizontalTurnSpeed: "40",
      verticalTurnSpeed: "40",
      verticalLimit: "(-45°, +90°)",
      backblast: "4 m behind sentry (knocks down Helldivers)"
    },
    projectile: {
      type: "70mm STANDARD ROCKET P",
      mass: "6 kg",
      muzzleVelocity: "100 m/s",
      drag: "0%",
      gravity: "10% (flat trajectory)",
      standardDamage: "525",
      durableDamage: "525",
      penetration: "AP5 Anti-Tank I (AP0 at extreme angles)",
      demolition: "30",
      stagger: "35",
      push: "10"
    },
    explosion: {
      innerRadius: "1 m",
      outerRadius: "4 m",
      shockwaveRadius: "6 m (50% smaller than Autocannon Sentry)",
      innerDamage: "150 Explosion",
      outerDamage: "149 → 0",
      penetration: "AP3 Medium",
      demolition: "30",
      stagger: "30",
      push: "10"
    },
    hiddenMechanics: [
      "Fires 16 rockets then performs short reload animation",
      "Backblast: 4m cone behind sentry knocks down and lightly damages Helldivers",
      "Known bug: Shock Absorption Gel only upgrades first pod 50% (actual total ammo +25%), model doesn't display upgraded ammo",
      "Higher single-shot damage than Autocannon Sentry, more total ammo, but lower DPS",
      "Can switch targets after lock-on (unique among heavy sentries)"
    ]
  },

  "A/M-23 EMS Mortar Sentry": {
    sentryStats: {
      mainHealth: "400 (600 upgraded)",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "180 sec",
      fireMode: "Semi-auto",
      fireRate: "10 RPM (1 shot per 6 seconds)",
      recoil: "6.25 (H 2.5 / V 10)",
      spread: "↔[50.00] ↕[50.00]",
      ergonomics: "65",
      ammoCapacity: "15 (23 upgraded)"
    },
    targetingSystem: {
      detectionRange: "125 m",
      minRange: "15 m",
      horizontalTurnSpeed: "55",
      verticalTurnSpeed: "55",
      verticalLimit: "(+35°, +89°)"
    },
    projectile: {
      type: "EMS MORTAR SHELL P",
      mass: "70 kg",
      muzzleVelocity: "100 m/s",
      drag: "25%",
      gravity: "600%",
      standardDamage: "0 (no direct damage)",
      penetration: "AP6 Anti-Tank II",
      demolition: "10",
      stagger: "30",
      push: "10"
    },
    explosion: {
      type: "EMS MORTAR SHELL P IE",
      innerRadius: "1 m",
      outerRadius: "10 m",
      shockwaveRadius: "12 m",
      aoeDuration: "7 sec",
      damage: "0 (no damage, status effect only)",
      penetration: "AP6 Anti-Tank II",
      secondaryExplosion: { innerRadius: "1 m", outerRadius: "2 m", shockwaveRadius: "3 m", innerDamage: "150" },
      demolition: "30",
      stagger: "50",
      push: "0"
    },
    statusEffects: {
      stun: {
        type: "Stun Medium",
        duration: "3 sec",
        statusStrength: "100"
      }
    },
    hiddenMechanics: [
      "Fires single shots (unlike M-12's 4-round burst)",
      "Lower downtime than standard mortar (30s minimum)",
      "Cross-Platform Compatibility upgrade: prioritizes marked targets",
      "Direct hit on Helldiver head can be lethal (150 explosion damage)",
      "Patch 1.004.000: stagger 10→50, push 40→0"
    ]
  },

  "A/LAS-98 Laser Sentry": {
    sentryStats: {
      mainHealth: "400 (600 upgraded)",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "180 sec",
      ammoType: "Heat-based (not ammunition)",
      ammoCapacity: "25 seconds sustained fire",
      fireRate: "60 rpm",
      recoil: "0 (H 0 / V 0)",
      spread: "↔[5.00] ↕[5.00]",
      ergonomics: "65",
      beamRange: "200 m"
    },
    targetingSystem: {
      detectionRange: "50 m (shortest direct-fire sentry)",
      targetSelection: "Prioritizes small/medium enemies",
      lockBehavior: "Continuously fires at target until destroyed/overheats/sentry destroyed",
      horizontalTurnSpeed: "80",
      verticalTurnSpeed: "50",
      verticalLimit: "(-60°, +90°)",
      specialBehavior: "Does not rotate head (unlike other sentries) - looks one direction only"
    },
    heatSystem: {
      overheatThreshold: "200 °C (250 °C after patch 1.006.202)",
      warmupTime: "0.5 sec",
      heatPerSecond: "8 °C/sec",
      coolPerSecCold: "7.5 (Extreme Cold)",
      coolPerSecStandard: "5 (Standard)",
      coolPerSecHot: "3.8 (Intense Heat)",
      cooldownAfterOverheat: "RELOAD NEEDED (requires heat sink replacement)",
      warningThreshold: "80% capacity triggers buzzing alarm"
    },
    projectile: {
      type: "SWP LASER SENTRY B",
      standardDamage: "350 DPS Laser",
      durableDamage: "200",
      penetration: "AP4 Heavy (all angles)",
      statusApplied: "Fire (strength 1.5)",
      demolition: "20",
      stagger: "0",
      push: "0"
    },
    statusEffects: {
      fire: {
        duration: "3 sec",
        damage: "100 Fire/sec",
        penetration: "AP4 Heavy (AP0 at extreme angles)"
      }
    },
    deathExplosion: {
      damage: "400 Fire",
      statusApplied: "Fire (strength 20)",
      penetration: "AP3 Medium",
      demolition: "30",
      stagger: "20",
      push: "40"
    },
    hiddenMechanics: [
      "Does not benefit from Shock Absorption Gel (no ammo)",
      "Does not benefit from Enhanced Combustion (not in applicable module list)",
      "ICE (internal cooling element) warns at 80% capacity",
      "Overheating causes self-destruction with 400 Fire damage explosion",
      "AI issues - often self-destructs before reaching lifetime limit",
      "Players must help clear targets quickly to allow cooling",
      "Patch 1.006.202: heat capacity 200→250°C (corresponds to 25s duration)"
    ]
  },

  "A/FLAM-40 Flame Sentry": {
    sentryStats: {
      mainHealth: "400",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "150 sec",
      fireRate: "Continuous spray",
      recoil: "0 (H 0 / V 0)",
      spread: "↔[50.00] ↕[25.00] (very wide scatter)",
      ergonomics: "65",
      ammoCapacity: "600"
    },
    targetingSystem: {
      detectionRange: "~35 m (upgraded 34m, from 20m)",
      minRange: "4 m (before ignition)",
      targetSelection: "Standard targeting",
      horizontalTurnSpeed: "140 (fastest of all sentries)",
      verticalTurnSpeed: "140 (fastest of all sentries)",
      verticalLimit: "(-45°, +90°)",
      ignitionTime: "~1 sec required before firing",
      reignition: "Flame extinguishes after 12s without engagement, then requires re-ignition and min range applies again"
    },
    projectile: {
      type: "SWP FLAME SENTRY S",
      element: "Fire",
      directDamage: "3 Fire (standard/durable)",
      penetration: "AP4 Heavy (all angles including extreme)",
      statusEffects: [
        { type: "Fire", strength: 3, duration: "3 sec" },
        { type: "FlamerSlowed", strength: 2, duration: "0.5 sec" },
        { type: "Fire_Panic", strength: 4, duration: "1 sec" }
      ],
      demolition: "10",
      stagger: "5",
      push: "5"
    },
    statusEffects: {
      fire: {
        duration: "3 sec",
        damage: "100 Fire/sec",
        penetration: "AP4 Heavy"
      }
    },
    deathExplosion: {
      damage: "400 Fire",
      statusApplied: "Fire (strength 20)",
      penetration: "AP3 Medium",
      demolition: "30",
      stagger: "20",
      push: "40"
    },
    hiddenMechanics: [
      "Shortest cooldown of all sentries (100s base, 85.5s upgraded)",
      "Highest turn speed of all sentries (140°/s)",
      "Requires ~1 second ignition time before first fire",
      "Min range 4m only applies before ignition; after ignition, min range restriction lifts",
      "Flame extinguishes after 12s without engagement",
      "Fire damage resistance: 95% (nearly immune to fire)",
      "Fuel canister prone to explosion when ruptured (death explosion)",
      "Patch 1.006.202 bug: couldn't damage enemies within 14m (fixed in 1.006.300)"
    ]
  },

  "A/GM-17 Gas Mortar Sentry": {
    sentryStats: {
      mainHealth: "400 (600 upgraded)",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "180 sec",
      fireMode: "Semi-auto",
      fireRate: "~32 RPM",
      recoil: "6.25 (H 2.5 / V 10)",
      spread: "↔[50.00] ↕[50.00]",
      ammoCapacity: "15 (23 upgraded)"
    },
    targetingSystem: {
      detectionRange: "125 m",
      minRange: "15 m",
      targetSelection: "Prioritizes enemies NOT yet exhibiting gas symptoms (unique algorithm)",
      horizontalTurnSpeed: "55",
      verticalTurnSpeed: "55",
      verticalLimit: "(+35°, +89°)",
      lockTime: "~2 sec with clear line of sight"
    },
    projectile: {
      type: "GAS MORTAR SHELL P",
      mass: "70 kg",
      muzzleVelocity: "100 m/s",
      drag: "25%",
      gravity: "600%",
      standardDamage: "20",
      durableDamage: "2",
      penetration: "AP0 Unarmored I",
      demolition: "10",
      stagger: "30",
      push: "10"
    },
    explosion: {
      type: "GAS MORTAR SHELL P IE",
      innerRadius: "2 m",
      outerRadius: "7 m",
      shockwaveRadius: "7 m",
      aoeDuration: "15 sec",
      damage: "0 Gas (no direct damage, status effect only)",
      penetration: "AP6 Anti-Tank II",
      demolition: "30",
      stagger: "10",
      push: "20"
    },
    statusEffects: {
      gas: {
        type: "Gas",
        duration: "6 sec",
        damage: "25 Gas/sec (standard/durable)",
        penetration: "AP6 Anti-Tank II",
        statusStrength: "100"
      },
      gasConfusion: {
        type: "Gas Confusion",
        duration: "5 sec",
        statusStrength: "100"
      }
    },
    hiddenMechanics: [
      "Unique targeting: prioritizes enemies not yet showing gas symptoms",
      "Gas now also slows confused enemies by 25% (post-patch)",
      "Cross-Platform Compatibility upgrade: prioritizes marked targets",
      "Friendlies easily caught in gas - stay upwind",
      "Clear line of sight enables 2-second target lock"
    ]
  },

  // ============================================================
  // 九、防御工事 - 隐藏信息
  // ============================================================

  "E/MG-101 HMG Emplacement": {
    emplacementStats: {
      mainHealth: "1000",
      mainArmor: "AV2 Light",
      durability: "0%",
      explosionResistance: "0%",
      fireMode: "Auto (manned)",
      fireRate: "660 rpm",
      dps: "2200",
      magazineSize: "300 per barrel",
      totalAmmo: "600 (dual barrel)",
      ergonomics: "65",
      demoForce: "40"
    },
    targetingSystem: {
      rotationRange: "360° full rotation",
      rotationSpeed: "Very slow base rotation",
      fastAimCone: "Front ~120° cone not limited by base rotation speed",
      reloadable: "No - cannot reload or repair",
      sustainedFire: "~30 seconds (affected by Extreme Cold)"
    },
    projectile: {
      type: "Rifle 12.5x100mm FMJ",
      mass: "52 g",
      muzzleVelocity: "880 m/s",
      drag: "30%",
      gravity: "100%",
      penetrationSlowdown: "25%",
      standardDamage: "200",
      durableDamage: "40",
      penetration: "AP4 Heavy (AP0 at extreme angles)",
      demolition: "20",
      stagger: "25",
      push: "15"
    },
    hiddenMechanics: [
      "Dual-barrel design - both fire simultaneously (11 rounds/sec total)",
      "Can sustain fire ~30 seconds before ammo depletion",
      "Base rotation very slow - use 120° front cone for quick aiming",
      "Cannot be reloaded or repaired once deployed",
      "Structure itself blocks incoming projectiles (can be used as cover)",
      "Cannot withstand Annihilator Tank main cannon or Charger/Bile Titan melee",
      "Patch 1.000.400: rotation speed +100%",
      "Patch 1.001.100: stagger 20→25, can damage Chargers/Bile Titans/Impalers/Hulks",
      "Different from MG-206 support weapon: higher damage, fixed fire rate, non-reloadable"
    ]
  },

  "E/AT-12 Anti-Tank Emplacement": {
    emplacementStats: {
      mainHealth: "300",
      mainArmor: "AV2 Light",
      durability: "80%",
      explosionResistance: "0%",
      fireMode: "Auto (manned)",
      fireRate: "60 rpm",
      magazineSize: "30",
      ergonomics: "65"
    },
    targetingSystem: {
      trackingMechanism: "None - manual aiming only, gravity drop only",
      rotationSpeed: "Very slow (about half of HMG Emplacement)",
      rotationLimitation: "Slow rotation makes it dangerous in close combat or multi-direction attacks",
      entryLimitation: "Can only enter from front or top seat; uneven terrain may prevent entry",
      deployHazard: "Assembly launches top objects (including Helldivers) flying"
    },
    projectile: {
      type: "ET Cannon 75mm APHE",
      mass: "6.5 kg",
      muzzleVelocity: "625 m/s",
      drag: "75% (high drag)",
      gravity: "100%",
      penetrationSlowdown: "25%",
      standardDamage: "1300",
      durableDamage: "1300",
      penetration: "AP6 Anti-Tank II (AP3 Medium at extreme angles)",
      demolition: "30",
      stagger: "50",
      push: "25"
    },
    explosion: {
      innerRadius: "3 m",
      outerRadius: "6 m",
      shockwaveRadius: "7 m",
      innerDamage: "150 Explosion",
      outerDamage: "149 → 0",
      penetration: "AP3 Medium",
      demolition: "30",
      stagger: "60",
      push: "40"
    },
    hiddenMechanics: [
      "18% higher single-shot damage than MLS-4X Commando (1300 vs 1100)",
      "More ammo, faster fire rate, auto-reloading vs Commando",
      "Can hit targets beyond 300m",
      "Can destroy enemy buildings",
      "Projectile has drop (gravity-affected)",
      "Auto-recalls after 30 rounds depleted",
      "Deployment assembly launches anyone standing on top flying",
      "Excellent against Automatons (Hulk/Factory Strider/Tank/Dropship/Gunship)",
      "Can destroy Fabricators, Cannon Turrets, Command Bunkers",
      "Weakness: operator vulnerable to flanking (Berserkers/Hunters)"
    ]
  },

  "FX-12 Shield Generator Relay": {
    shieldStats: {
      shieldCapacity: "4000",
      shieldRegenRate: "400 shield/sec",
      shieldRegenDelay: "0.01 sec (nearly instant)",
      shieldBreakDelay: "45 sec (permanently disabled after breaking)",
      shieldRadius: "15 m",
      shieldArmor: "AV0 Unarmored I",
      mainHealth: "450 (675 upgraded)",
      mainArmor: "AV2 Light",
      duration: "40 sec"
    },
    hiddenMechanics: [
      "Shield CANNOT regenerate once broken - permanently disabled for duration",
      "360° coverage including different floors (passes through solid objects)",
      "Blocks both friendly AND enemy projectiles - external cannot shoot in, internal can shoot out",
      "Explosive weapons detonate on shield surface (can self-harm when walking out)",
      "2 Hellpods can destroy the shield",
      "Blocks Blizzard/Sandstorm/Acid Storm environmental effects",
      "Terminids prioritize attacking the shield generator",
      "Bile Titan: close-range bile spray explodes on shield, damaging its own head",
      "Mines inside shield: external shooting won't trigger them",
      "Historical: radius 8m→15m, regen 300→400, duration 30s→40s"
    ]
  },

  "A/ARC-3 Tesla Tower": {
    sentryStats: {
      mainHealth: "600 (900 upgraded) - highest HP sentry",
      mainArmor: "AV1 Unarmored II",
      durability: "80%",
      explosionResistance: "0% standard, 50% upgraded",
      lifetime: "150 sec",
      chargeTime: "1 sec",
      ammoType: "Infinite (electricity-based)"
    },
    targetingSystem: {
      arcRange: "20 m (line of sight)",
      arcVelocity: "2000 m/s (instantaneous)",
      arcAimAngle: "180°",
      chainCount: "2 (default) + 2 (Circuit Expansion upgrade)",
      chainTurnAngle: "300° max horizontal (target to target)",
      verticalLimitation: "Severely lacks vertical climbing ability - cannot chain across small height differences",
      targetSelection: "Prioritizes low HP/low armor targets (will switch from Charger to Helldiver!)",
      targetList: "Helldivers (non-prone), enemy non-SEAF units, certain stratagems, destructibles (Terminid Eggs, Exploding Barrels)",
      nonTargets: "Citizens and Generators (but can be hit as chain conduit)",
      lineOfSight: "Measured from 2D ground plane - protruding Hellpods can block"
    },
    projectile: {
      type: "Arc Lightning",
      standardDamage: "600",
      durableDamage: "600",
      penetration: "AP4 Heavy (AP0 at extreme angles)",
      statusApplied: "Stun Small (strength 8)",
      demolition: "20",
      stagger: "20 (35 upgraded)",
      push: "10"
    },
    hiddenMechanics: [
      "Will target Helldivers if they are lowest HP/armor target in range (NON-PRONE only)",
      "Prone (lying down) makes you immune to Tesla Tower attacks",
      "Dolphin diving allows quick passage through arc range",
      "Ragdoll from height difference will still be hit",
      "Oxygenator light armor: running perpendicular to arc at sufficient distance can dodge",
      "Scout/Reduced Signature armor: reduces targeting range 20m→16m/14m; crouching reduces additional 25%",
      "Arc can conduct through FRV, Patriot Exosuit, Pelican interiors",
      "Self-damage: same height leg hit ~30 damage; >1m height chest hit ~50 damage",
      "Acid Storms: damage doubled",
      "Electrical Conduit armor: greatly reduces damage",
      "Deploys 2nd tower within 20m causes arcs to stick on other tower (can't attack nearby enemies)",
      "Historical: charge time 3s→1s, cooldown 150→120s, stagger 20→35, added moderate stun accumulation"
    ]
  },

  "MD-6 Anti-Personnel Minefield": {
    minefieldStats: {
      mineCount: "48 (6 salvos × 8 mines)",
      deploymentRadius: "25-30 m diameter",
      deploymentDistance: "10-20 m (terrain-dependent)",
      deployerHealth: "250",
      deployerArmor: "AV1 Unarmored II"
    },
    mineStats: {
      triggerMechanism: "Pressure RELEASE (not pressure application)",
      triggerTargets: "Any unit (enemies/Helldivers/vehicles/citizens)",
      explosionInnerRadius: "1.2 m",
      explosionOuterRadius: "5 m",
      shockwaveRadius: "7 m",
      innerDamage: "700 Explosion",
      outerDamage: "699 → 0",
      penetration: "AP3 Medium",
      demolition: "30",
      stagger: "30",
      push: "30"
    },
    hiddenMechanics: [
      "Chain explosion: dense mines can trigger neighbors, destroying many mines at once",
      "Any damage (including AoE) triggers immediate detonation - can shoot ground mines to attack enemies",
      "Eagle/Orbital area damage destroys nearby mines (wastes them)",
      "Deployer vulnerable after Hellpod arrival - early destruction destroys reserve mines without damage",
      "Mines landing on friendly sentries detonate immediately",
      "Shield Generator Relay: external shooting won't trigger internal mines",
      "Historical: damage 250→350→700, cooldown 180→120s, deployment radius +20%"
    ]
  }
};

function supplementStratagemData() {
  let updatedCount = 0;

  for (const [categoryKey, category] of Object.entries(stratagemData)) {
    for (const [subcategoryKey, subcategory] of Object.entries(category)) {
      if (Array.isArray(subcategory)) {
        for (const stratagem of subcategory) {
          if (supplementDetails[stratagem.name]) {
            const details = supplementDetails[stratagem.name];
            Object.assign(stratagem, details);
            updatedCount++;
            console.log(`✅ ${stratagem.name} - 补充多重模式/隐藏信息成功`);
          }
        }
      } else if (Array.isArray(category)) {
        for (const stratagem of category) {
          if (supplementDetails[stratagem.name]) {
            const details = supplementDetails[stratagem.name];
            Object.assign(stratagem, details);
            updatedCount++;
            console.log(`✅ ${stratagem.name} - 补充多重模式/隐藏信息成功`);
          }
        }
      }
    }
  }

  fs.writeFileSync(path.join(__dirname, '../stats/stratagem-战备.json'), JSON.stringify(stratagemData, null, 2), 'utf8');
  console.log(`\n📊 总计补充 ${updatedCount} 个战备的多重模式与隐藏信息`);
  console.log(`💾 数据已保存到 stats/stratagem-战备.json`);
}

supplementStratagemData();
