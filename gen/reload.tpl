/// Tactical reloads, one routine for each gun. `f` runs from 0 to 1.
///
/// `reload` fills `o`: how the gun is held (0 to 2 offset, 3 to 5 turn), ink in the fresh and the old tank (6, 7),
/// 1 when the new magazine is in the air (8), then seven transforms of 12 numbers from 10 on:
/// magazine, slide or barrels, left hand, lever or left slide, left magazine, right hand, new magazine.
/// Then, for pistols that leave the hand: the left hand by itself (LEFT_HAND) and the right gun's own motion (FRAME).
/// Everything but the right gun's own parts is given inside that motion, so whoever draws the gun applies FRAME first.
/// The tables are times and places: time, value or x y z, then how to arrive (1 speeding up, 2 slowing down).
/// The tables were worked out by `gen/tables.mjs` from the guns' own measurements.
namespace ink

pub const RIG: u64 = 94
const DROP2: f32 = 17.0

pub struct V3 {
    x: f32
    y: f32
    z: f32
}

@inline
pub fn v3(x: f32, y: f32, z: f32) -> V3 { V3 { x, y, z } }
@inline
pub fn plus(a: V3, b: V3) -> V3 { V3 { x: a.x + b.x, y: a.y + b.y, z: a.z + b.z } }
@inline
pub fn less(a: V3, b: V3) -> V3 { V3 { x: a.x - b.x, y: a.y - b.y, z: a.z - b.z } }
@inline
pub fn times(a: V3, k: f32) -> V3 { V3 { x: a.x * k, y: a.y * k, z: a.z * k } }

priv fn mixing(t: f32, how: f32) -> f32 {
    if how == 1.0 { t * t } else { if how == 2.0 { 1.0 - (1.0 - t) * (1.0 - t) } else { t * t * (3.0 - 2.0 * t) } }
}

/// One number from a table of time, value, how.
priv fn key1(f: f32, k: [f32]) -> f32 {
    let n = k.len()
    if f <= k[0] { return k[1] }
    let i: u64 = 3
    while i < n {
        if f <= k[i] {
            let t = (f - k[i - 3]) / (k[i] - k[i - 3])
            return k[i - 2] + (k[i + 1] - k[i - 2]) * mixing(t, k[i + 2])
        }
        i += 3
    }
    k[n - 2]
}

/// One place from a table of time, x, y, z, how.
priv fn key3(f: f32, k: [f32]) -> V3 {
    let n = k.len()
    if f <= k[0] { return v3(k[1], k[2], k[3]) }
    let i: u64 = 5
    while i < n {
        if f <= k[i] {
            let t = mixing((f - k[i - 5]) / (k[i] - k[i - 5]), k[i + 4])
            return v3(k[i - 4] + (k[i + 1] - k[i - 4]) * t, k[i - 3] + (k[i + 2] - k[i - 3]) * t, k[i - 2] + (k[i + 3] - k[i - 2]) * t)
        }
        i += 5
    }
    v3(k[n - 4], k[n - 3], k[n - 2])
}

priv fn bump(f: f32, a: f32, b: f32) -> f32 { if f <= a || f >= b { 0.0 } else { std.f32.sin((f - a) / (b - a) * 3.14159265) } }

/// Moves by `p` and turns by `r` (y, then z, then x) about the point `c`.
pub fn swivel(mut o: [f32], at: u64, p: V3, r: V3, c: V3) {
    let cx = std.f32.cos(r.x)
    let sx = std.f32.sin(r.x)
    let cy = std.f32.cos(r.y)
    let sy = std.f32.sin(r.y)
    let cz = std.f32.cos(r.z)
    let sz = std.f32.sin(r.z)
    o[at] = cy * cz
    o[at + 1] = 0.0 - cy * sz * cx + sy * sx
    o[at + 2] = cy * sz * sx + sy * cx
    o[at + 4] = sz
    o[at + 5] = cz * cx
    o[at + 6] = 0.0 - cz * sx
    o[at + 8] = 0.0 - sy * cz
    o[at + 9] = sy * sz * cx + cy * sx
    o[at + 10] = 0.0 - sy * sz * sx + cy * cx
    o[at + 3] = p.x + c.x - (o[at] * c.x + o[at + 1] * c.y + o[at + 2] * c.z)
    o[at + 7] = p.y + c.y - (o[at + 4] * c.x + o[at + 5] * c.y + o[at + 6] * c.z)
    o[at + 11] = p.z + c.z - (o[at + 8] * c.x + o[at + 9] * c.y + o[at + 10] * c.z)
}

/// o[at] = o[a] then o[b] inside it. `at` may be either of them.
pub fn chain(mut o: [f32], at: u64, a: u64, b: u64) {
    let t: [f32; 12] = [0.0; 12]
    let r: u64 = 0
    while r < 3 {
        let k = a + r * 4
        let c: u64 = 0
        while c < 4 {
            t[r * 4 + c] = o[k] * o[b + c] + o[k + 1] * o[b + 4 + c] + o[k + 2] * o[b + 8 + c] + (if c == 3 { o[k + 3] } else { 0.0 })
            c += 1
        }
        r += 1
    }
    r = 0
    while r < 12 {
        o[at + r] = t[r]
        r += 1
    }
}

/// Where a point ends up.
pub fn through(m: [f32], at: u64, p: V3) -> V3 {
    v3(m[at] * p.x + m[at + 1] * p.y + m[at + 2] * p.z + m[at + 3], m[at + 4] * p.x + m[at + 5] * p.y + m[at + 6] * p.z + m[at + 7], m[at + 8] * p.x + m[at + 9] * p.y + m[at + 10] * p.z + m[at + 11])
}

/// Thrown away: falls and tumbles.
priv fn fling(mut o: [f32], at: u64, t: f32, v: V3, w: V3, c: V3) {
    swivel(mut o, at, v3(v.x * t, v.y * t - DROP2 * t * t, v.z * t), times(w, t), c)
}

/// How long each reload takes, in seconds.
pub const TAKES: [f32; 6] = [2.3, 2.5, 2.9, 2.0, 2.4, 3.0]
const MAG: u64 = 10
const SLIDE: u64 = 22
const LEFT: u64 = 34
const LEVER: u64 = 46
const MAGL: u64 = 58
const RIGHT: u64 = 70
const FRESH: u64 = 82
const SPARE: u64 = 94
pub const LEFT_HAND: u64 = 120
pub const FRAME: u64 = 132

priv fn still(mut o: [f32], at: u64) { swivel(mut o, at, v3(0.0, 0.0, 0.0), v3(0.0, 0.0, 0.0), v3(0.0, 0.0, 0.0)) }

pub fn reload(mut o: [f32], gun: u64, f: f32, low: f32) {
    let none = v3(0.0, 0.0, 0.0)
    for i in 0..6u64 { o[i] = 0.0 }
    o[6] = low
    o[7] = low
    o[8] = 0.0
    for i in 0..8u64 { still(mut o, MAG + i * 12) }
    let home = key3(gun.to_f32(), {{HOLDS}})
    let stand: f32 = if gun == 0 || gun == 2 || gun == 3 { 1.35 } else { 0.0 }
    swivel(mut o, LEFT, home, v3(0.0, 0.0, stand), none)
    if gun == 4 {
        swivel(mut o, LEVER, home, none, none)
        swivel(mut o, MAGL, home, none, none)
    }
    swivel(mut o, LEFT_HAND, home, none, none)
    still(mut o, FRAME)
    if f <= 0.0 || f >= 1.0 { return }
    let s = f * TAKES[gun]
    if gun == 0 { amp_fire(mut o, f, s) }
    if gun == 1 { street_riot(mut o, f, s) }
    if gun == 2 { bass_cannon(mut o, f, s) }
    if gun == 3 { cyber_pulse(mut o, f, s) }
    if gun == 4 { dual_sync(mut o, f, s) }
    if gun == 5 { synth_wave(mut o, f, low) }
    if o[6] == 1.0 && gun != 5 { o[7] = 1.0 }
    let near = key1(f, {{[[0,0],[.13,1],[.72,1],[1,0]]}})
    o[0] -= 0.9 * near
    o[1] += 0.35 * near
    o[2] += 0.5 * near
}

priv fn hold_at(mut o: [f32], off: V3, turn: V3) {
    o[0] = off.x
    o[1] = off.y
    o[2] = off.z
    o[3] = turn.x
    o[4] = turn.y
    o[5] = turn.z
}

/// Twist the drum out, rip it away, twist a new one in, palm slap, rack the handle.
priv fn amp_fire(mut o: [f32], f: f32, s: f32) {
    let none = v3(0.0, 0.0, 0.0)
    let c = v3({{c0}})
    let h = key3(f, {{[[0,H0],[.11,under],[.175,under],[.25,add3(c0,[-.9,-4.0,-2.6]),1],[.34,AWAY3,1],[.40,AWAY3],[.55,add3(c0,[-.2,-3.2,-.7]),2],[.62,under,1],[.655,add3(c0,[.1,-2.3,-.5]),2],[.69,add3(under,[0,-.05,0]),1],[.78,[.95,1.28,-.72]],[.84,[-.15,1.30,-.78]],[.875,[.05,1.75,-1.3],2],[1,H0]]}})
    swivel(mut o, LEFT, h, key3(f, {{[[0,upright],[.11,[0,0,0]],[.18,[.5,0,0]],[.55,[-.5,0,0]],[.62,[0,0,0]],[.70,[0,0,0]],[.78,[-1.5,0,.2]],[.87,[-1.5,0,.2]],[1,upright]]}}), none)
    let q = less(h, v3({{under}}))
    let tw = key1(f, {{[[.11,0],[.175,.75]]}})
    if f >= 0.115 {
        if f < 0.25 { swivel(mut o, MAG, q, v3(tw, 0.0, 0.0), c) } else {
            swivel(mut o, MAG, v3({{add3([-.9,-4.0,-2.6],[0,1.28,.15])}}), v3(tw, 0.0, 0.0), c)
            fling(mut o, SPARE, s - 0.25 * TAKES[0], v3(-5.0, -1.0, -7.0), v3(3.0, 2.0, 1.0), c)
            chain(mut o, MAG, MAG, SPARE)
        }
    }
    if f > 0.36 && f < 0.625 {
        o[8] = 1.0
        swivel(mut o, FRESH, q, v3(key1(f, {{[[.54,-.8],[.62,0]]}}), 0.0, 0.0), c)
    }
    if f >= 0.625 {
        still(mut o, MAG)
        o[6] = 1.0
    }
    swivel(mut o, SLIDE, v3(key1(f, {{[[.78,0],[.84,-1.0],[.853,-1.0],[.875,0,1]]}}), 0.0, 0.0), none, none)
    hold_at(mut o,
        v3(key1(f, {{[[0,0],[.12,-.7],[.7,-.7],[1,0]]}}), key1(f, {{[[0,0],[.12,1.5],[.66,1.5],[.78,.5],[1,0]]}}) + bump(f, 0.615, 0.67) * 0.22 + bump(f, 0.69, 0.73) * 0.14, 0.0),
        v3(key1(f, {{[[0,0],[.10,.55],[.66,.50],[.76,-.12],[.88,-.10],[1,0]]}}), key1(f, {{[[0,0],[.12,.16],[.7,.16],[1,0]]}}), key1(f, {{[[0,0],[.11,.30],[.62,.26],[.76,.06],[1,0]]}}) + bump(f, 0.62, 0.68) * 0.10 + bump(f, 0.69, 0.74) * 0.07 - bump(f, 0.86, 0.93) * 0.06))
}

/// Lever, barrels drop open, spent canisters fall out, a new pair goes in, snapped shut with a flick.
priv fn street_riot(mut o: [f32], f: f32, s: f32) {
    let none = v3(0.0, 0.0, 0.0)
    let hinge = v3({{hinge}})
    let c = v3(3.11, -0.95, 0.0)
    let open = key1(f, {{[[.09,0],[.17,-.62,1],[.20,-.55,2],[.66,-.55],[.72,0,1]]}})
    swivel(mut o, SLIDE, none, v3(0.0, 0.0, open), hinge)
    let seat = through(o, SLIDE, v3(3.11, -1.90, 0.0))
    let grab = through(o, SLIDE, v3({{H1}}))
    let away = v3({{AWAY3}})
    swivel(mut o, LEVER, none, v3(0.0, 0.0, key1(f, {{[[.03,0],[.08,-.42],[.60,-.42],[.72,0,1]]}})), v3(0.45, 1.05, 0.0))
    let home = v3({{H1}})
    let t: [f32; 60] = [0.0, home.x, home.y, home.z, 0.0, 0.16, grab.x, grab.y, grab.z, 0.0, 0.22, grab.x, grab.y - 0.5, grab.z - 0.6, 0.0,
        0.34, away.x, away.y, away.z, 1.0, 0.38, away.x, away.y, away.z, 0.0, 0.50, seat.x - 0.5, seat.y - 2.6, seat.z - 0.6, 2.0,
        0.57, seat.x, seat.y, seat.z, 1.0, 0.62, seat.x, seat.y, seat.z, 0.0, 0.68, grab.x, grab.y, grab.z, 0.0,
        0.72, home.x, home.y, home.z, 1.0, 1.0, home.x, home.y, home.z, 0.0, 1.1, home.x, home.y, home.z, 0.0]
    let h = key3(f, t)
    swivel(mut o, LEFT, h, v3(0.0, 0.0, if f > 0.09 && f < 0.72 { open * 0.9 } else { 0.0 }), none)
    swivel(mut o, MAG, none, v3(0.0, 0.0, open), hinge)
    if f >= 0.205 && f < 0.57 {
        fling(mut o, SPARE, s - 0.205 * TAKES[1], v3(-3.5, -1.5, -0.8), v3(0.4, 0.2, -2.6), c)
        chain(mut o, MAG, SLIDE, SPARE)
    }
    if f > 0.35 && f < 0.57 {
        o[8] = 1.0
        swivel(mut o, FRESH, less(h, seat), none, none)
        chain(mut o, FRESH, FRESH, SLIDE)
        swivel(mut o, SPARE, none, v3(0.0, key1(f, {{[[.36,.5],[.55,0]]}}), 0.0), c)
        chain(mut o, FRESH, FRESH, SPARE)
    }
    if f >= 0.57 { o[6] = 1.0 }
    hold_at(mut o,
        v3(key1(f, {{[[0,0],[.15,-.9],[.62,-.9],[1,0]]}}), key1(f, {{[[0,0],[.14,1.0],[.62,1.0],[.71,.1,1],[.80,.35],[1,0]]}}) + bump(f, 0.565, 0.62) * 0.2, key1(f, {{[[0,0],[.70,0],[.735,.5],[.85,0]]}})),
        v3(key1(f, {{[[0,0],[.12,.38],[.62,.42],[.74,-.10],[.86,0],[1,0]]}}), key1(f, {{[[0,0],[.14,.22],[.64,.22],[.8,0],[1,0]]}}), key1(f, {{[[0,0],[.13,.40],[.60,.44],[.70,.02,1],[.76,.24,2],[1,0]]}}) + bump(f, 0.565, 0.62) * 0.07))
}

/// Unscrew the back tank, slide in a full one, lock it, then crank up the pressure.
priv fn bass_cannon(mut o: [f32], f: f32, s: f32) {
    let none = v3(0.0, 0.0, 0.0)
    let c = v3(-2.74, 1.24, 0.0)
    let grab = v3({{grab2}})
    let q = key3(f, {{[[.19,[0,0,0]],[.27,out],[.34,add3(out,[-2.4,-5.5,-3.4]),1]]}})
    let q2 = key3(f, {{[[.36,add3(out,[-2.4,-6,-3.4])],[.47,out,2],[.55,[0,0,0],1]]}})
    let a = key1(f, {{[[.67,0],[.88,-12.566]]}})
    let cw = v3(-2.80 + std.f32.cos(a) * 0.78, 2.90, 0.0 - std.f32.sin(a) * 0.78)
    let h = if f < 0.12 { key3(f, {{[[0,H2],[.12,grab2]]}}) } else { if f < 0.355 { plus(grab, q) } else { if f < 0.555 { plus(grab, q2) } else {
        let t: [f32; 25] = [0.555, grab.x, grab.y, grab.z, 0.0, 0.62, grab.x, grab.y, grab.z, 0.0, 0.675, cw.x, cw.y, cw.z, 0.0, 0.88, cw.x, cw.y, cw.z, 0.0, 1.0, {{H2}}, 0.0]
        key3(f, t)
    } } }
    swivel(mut o, LEFT, h, key3(f, {{[[0,upright],[.12,[.1,0,0]],[.18,[-.6,0,0]],[.36,[-.6,0,0]],[.47,[.5,0,0]],[.56,[.5,0,0]],[.62,[-.4,0,0]],[.675,[-2.7,0,0]],[.88,[-2.7,0,0]],[1,upright]]}}), none)
    if f < 0.30 { swivel(mut o, MAG, q, v3(key1(f, {{[[.12,0],[.19,-1.2]]}}), 0.0, 0.0), c) } else {
        swivel(mut o, MAG, key3(0.30, {{[[.27,out],[.34,add3(out,[-2.4,-5.5,-3.4]),1]]}}), v3(-1.2, 0.0, 0.0), c)
        fling(mut o, SPARE, s - 0.30 * TAKES[2], v3(-7.0, -2.0, -5.0), v3(1.0, 0.5, 2.0), c)
        chain(mut o, MAG, MAG, SPARE)
    }
    if f > 0.355 && f < 0.55 {
        o[8] = 1.0
        swivel(mut o, FRESH, q2, v3(1.2, 0.0, 0.0), c)
    }
    if f >= 0.55 {
        swivel(mut o, MAG, none, v3(key1(f, {{[[.555,1.2],[.62,0]]}}), 0.0, 0.0), c)
        o[6] = 1.0
    }
    swivel(mut o, SLIDE, none, v3(0.0, a, 0.0), v3(-2.80, 1.95, 0.0))
    hold_at(mut o,
        v3(key1(f, {{[[0,0],[.13,1.1],[.62,1.1],[.72,.5],[1,0]]}}), key1(f, {{[[0,0],[.13,.3],[.62,.3],[.72,-.3],[1,0]]}}), key1(f, {{[[0,0],[.13,-2.0],[.62,-2.0],[1,0]]}}) - bump(f, 0.545, 0.60) * 0.35),
        v3(key1(f, {{[[0,0],[.12,-.12],[.60,-.12],[.70,.12],[.9,.1],[1,0]]}}), key1(f, {{[[0,0],[.13,-.80],[.60,-.80],[.72,-.30],[1,0]]}}), key1(f, {{[[0,0],[.12,-.16],[.60,-.16],[.70,.05],[1,0]]}}) - bump(f, 0.545, 0.6) * 0.08 + (if f > 0.67 && f < 0.88 { std.f32.sin(a) * 0.025 } else { 0.0 })))
}

/// Lock the handle back, the empty falls free while the next is already coming, slap it home.
priv fn cyber_pulse(mut o: [f32], f: f32, s: f32) {
    let none = v3(0.0, 0.0, 0.0)
    let c = v3(2.62, -1.90, 0.0)
    let h = key3(f, {{[[0,H3],[.06,k3],[.115,add3(k3,[-1.0,.05,0])],[.15,add3(k3,[-1.0,.7,-.6])],[.24,AWAY3,1],[.26,AWAY3],[.40,add3(seat3,[-.5,-1.9,-.4]),2],[.47,seat3,1],[.51,add3(seat3,[0,-.2,0])],[.60,add3(k3,[-.8,1.7,-.9]),2],[.66,add3(k3,[-.6,.15,0]),1],[.70,add3(k3,[.2,-.5,-.5])],[.84,H3],[1,H3]]}})
    swivel(mut o, LEFT, h, key3(f, {{[[0,upright],[.06,[1.45,0,0]],[.15,[1.45,0,0]],[.26,[0,0,-.2]],[.50,[0,0,-.25]],[.60,[1.2,0,.6]],[.67,[1.6,0,0]],[.84,upright]]}}), none)
    swivel(mut o, SLIDE, v3(key1(f, {{[[.06,0],[.115,-1.0],[.648,-1.0],[.665,0,1]]}}), 0.0, 0.0), none, none)
    let d = above(s - 0.195 * TAKES[3], 0.0)
    if f >= 0.195 {
        swivel(mut o, MAG, v3(-0.12 * below(d * 6.0, 1.0), 0.0, 0.0), none, none)
        swivel(mut o, SPARE, v3(-1.65 * d, 0.0 - DROP2 * d * d - 2.2 * d, 0.0 - d), v3(0.5 * d, 0.3 * d, -1.3 * d), c)
        chain(mut o, MAG, MAG, SPARE)
    }
    if f > 0.26 && f < 0.47 {
        o[8] = 1.0
        swivel(mut o, FRESH, less(h, v3({{seat3}})), v3(0.0, 0.0, key1(f, {{[[.28,-.45],[.41,-.35],[.465,0]]}})), v3(2.35, -0.6, 0.0))
    }
    if f >= 0.47 {
        still(mut o, MAG)
        o[6] = 1.0
    }
    hold_at(mut o,
        v3(key1(f, {{[[0,0],[.12,-.6],[.7,-.6],[.92,0]]}}), key1(f, {{[[0,0],[.08,.3],[.20,1.5],[.50,1.4],[.62,.4],[.92,0]]}}) + bump(f, 0.465, 0.52) * 0.25 - bump(f, 0.655, 0.72) * 0.2, 0.0),
        v3(key1(f, {{[[0,0],[.08,.12],[.20,.80],[.50,.76],[.62,.10],[.72,.08],[.9,0]]}}), key1(f, {{[[0,0],[.2,.30],[.5,.30],[.62,.12],[.8,0]]}}), key1(f, {{[[0,0],[.10,.12],[.20,.42],[.48,.38],[.62,.10],[.9,0]]}}) + bump(f, 0.465, 0.52) * 0.10 - bump(f, 0.655, 0.72) * 0.10))
}

/// o[at], as seen from inside the right gun's own motion.
priv fn apart(mut o: [f32], at: u64) {
    let k = FRAME
    let n = SPARE
    for r in 0..3u64 {
        for c in 0..3u64 { o[n + r * 4 + c] = o[k + c * 4 + r] }
    }
    let x = o[k + 3]
    let y = o[k + 7]
    let z = o[k + 11]
    for r in 0..3u64 { o[n + r * 4 + 3] = 0.0 - (o[n + r * 4] * x + o[n + r * 4 + 1] * y + o[n + r * 4 + 2] * z) }
    chain(mut o, at, SPARE, at)
}

/// Each pistol jumps on its own when it fires: muzzle up, wrist back, slide open.
pub fn kickback(mut o: [f32], left: f32, right: f32) {
    let none = v3(0.0, 0.0, 0.0)
    let wrist = v3(-1.0, -1.4, 0.0)
    swivel(mut o, FRAME, v3(-0.95 * right, 0.10 * right, 0.0), v3(0.05 * right, 0.0, 0.46 * right), wrist)
    swivel(mut o, SLIDE, v3(-1.15 * right, 0.0, 0.0), none, none)
    swivel(mut o, MAGL, v3(-0.95 * left, 0.10 * left, 0.0), v3(-0.05 * left, 0.0, 0.46 * left), wrist)
    chain(mut o, LEFT, LEFT, MAGL)
    swivel(mut o, LEVER, v3(-1.15 * left, 0.0, 0.0), none, none)
    chain(mut o, LEVER, LEFT, LEVER)
    apart(mut o, LEFT)
    apart(mut o, LEVER)
    for i in 0..12u64 {
        o[MAGL + i] = o[LEFT + i]
        o[LEFT_HAND + i] = o[LEFT + i]
    }
}

/// Where one pistol is at moment `e` of its own turn and `f` of the whole reload. `q` is 1 on the right, -1 on the left.
priv fn pistol(mut o: [f32], at: u64, base: V3, q: f32, e: f32, f: f32) {
    // Flick up together; dip to the belt one at a time; then both lie on their sides and are cocked.
    let y = key1(f, {{[[0,0],[.05,.50,2],[.11,.10],[.16,0],[.64,0],[.71,.75,2],[.86,.70],[.97,0]]}}) + key1(e, {{[[.14,0],[.24,-2.9,2],[.265,-2.9],[.285,-3.5,1],[.32,-3.0],[.42,.25,2],[.47,0]]}})
    let x = key1(e, {{[[.14,0],[.25,-.9],[.32,-.8],[.44,0]]}})
    let z = key1(e, {{[[.14,0],[.25,-.55],[.32,-.45],[.44,0]]}}) + key1(f, {{[[.64,0],[.71,-.35],[.86,-.35],[.97,0]]}})
    let tip = key1(f, {{[[0,0],[.05,.42,2],[.11,.18],[.17,0]]}}) + key1(e, {{[[.14,0],[.23,.50],[.31,.42],[.42,-.10,2],[.48,0]]}}) + key1(f, {{[[.64,0],[.71,.10],[.86,.10],[.97,0]]}})
    let cant = key1(e, {{[[.14,0],[.24,.35],[.32,.30],[.43,0]]}}) - key1(f, {{[[.64,0],[.715,1.50,2],[.86,1.50],[.96,0]]}})
    let snap = bump(f, if q > 0.0 { 0.775 } else { 0.835 }, if q > 0.0 { 0.82 } else { 0.88 })
    swivel(mut o, at, plus(base, v3(x - 0.40 * snap, y, q * z)), v3(q * cant, 0.0, tip + 0.16 * snap), v3(-0.45, -1.0, 0.0))
}

/// Both empties drop out, one pistol goes down on a fresh magazine and then the other,
/// and the two are turned on their sides and cocked, right, left.
priv fn dual_sync(mut o: [f32], f: f32, s: f32) {
    let none = v3(0.0, 0.0, 0.0)
    let home = v3({{H4}})
    let c = v3(-0.3, -2.2, 0.0)
    let k: u64 = 0
    while k < 2 {
        let e: f32 = if k == 0 { f } else { f - 0.22 }
        let q: f32 = if k == 0 { 1.0 } else { -1.0 }
        let base = if k == 0 { none } else { home }
        let gun = if k == 0 { FRAME } else { LEFT }
        let hand = if k == 0 { RIGHT } else { LEFT_HAND }
        let mag = if k == 0 { MAG } else { MAGL }
        pistol(mut o, gun, base, q, e, f)
        for i in 0..12u64 { o[hand + i] = o[gun + i] }
        if f >= 0.055 && e < 0.20 {
            let d = (f - 0.055) * TAKES[4]
            swivel(mut o, mag, plus(base, v3(0.5 * d, 0.3 - 1.0 * d - DROP2 * d * d, q * 0.7 * d)), v3(q * 0.9 * d, 0.0, -3.0 * d), c)
        } else {
            // The fresh one waits on the belt, just where the pistol comes down.
            if e >= 0.20 && e < 0.285 { pistol(mut o, mag, base, q, 0.285, f) } else { for i in 0..12u64 { o[mag + i] = o[gun + i] } }
        }
        let slide = if k == 0 { SLIDE } else { LEVER }
        let t: f32 = if k == 0 { f } else { f - 0.06 }
        swivel(mut o, slide, v3(key1(t, {{[[.715,0],[.76,-1.35,2],[.775,-1.35],[.785,0,1]]}}) - 0.4 * bump(f, 0.05, 0.10), 0.0, 0.0), none, none)
        if k == 1 { chain(mut o, LEVER, LEFT, LEVER) }
        k += 1
    }
    apart(mut o, MAG)
    apart(mut o, RIGHT)
    apart(mut o, LEFT)
    apart(mut o, LEVER)
    apart(mut o, MAGL)
    apart(mut o, LEFT_HAND)
    if f >= 0.20 { o[6] = 1.0 }
    hold_at(mut o,
        v3(key1(f, {{[[0,0],[.12,-.3],[.80,-.3],[1,0]]}}), key1(f, {{[[0,0],[.12,.25],[.62,.35],[.74,.55],[1,0]]}}), 0.0),
        v3(0.0, key1(f, {{[[.14,0],[.24,.10],[.40,-.10],[.60,0]]}}), 0.0))
}

/// Rock the box out, the next one in, then the right hand works the bolt while the barrel charges up.
priv fn synth_wave(mut o: [f32], f: f32, low: f32) {
    let none = v3(0.0, 0.0, 0.0)
    let rock = v3(2.35, -0.1, 0.0)
    let h = key3(f, {{[[0,H5],[.14,seat5],[.20,seat5],[.27,add3(seat5,[.4,-1.7,-.5])],[.35,AWAY3,1],[.37,AWAY3],[.44,add3(seat5,[.5,-1.9,-.4]),2],[.49,seat5,1],[.54,seat5],[.66,H5],[1,H5]]}})
    swivel(mut o, LEFT, h, key3(f, {{[[0,[0,0,0]],[.14,[0,0,.1]],[.22,[0,0,.4]],[.44,[0,0,.4]],[.49,[0,0,0]]]}}), none)
    let q = less(h, v3({{seat5}}))
    if f >= 0.14 {
        if f < 0.355 { swivel(mut o, MAG, q, v3(0.0, 0.0, key1(f, {{[[.14,0],[.21,.40],[.35,.7]]}})), rock) } else { swivel(mut o, MAG, v3(0.0, -60.0, 0.0), none, none) }
    }
    if f > 0.36 && f < 0.49 {
        o[8] = 1.0
        swivel(mut o, FRESH, q, v3(0.0, 0.0, key1(f, {{[[.40,.55],[.485,0]]}})), rock)
    }
    if f >= 0.49 {
        still(mut o, MAG)
        o[6] = 1.0
    }
    let lift = key1(f, {{[[.585,0],[.63,-1.05],[.80,-1.05],[.84,0]]}})
    let back = key1(f, {{[[.63,0],[.69,-1.25],[.72,-1.25],[.785,0,1]]}})
    swivel(mut o, SLIDE, v3(back, 0.0, 0.0), v3(lift, 0.0, 0.0), v3(0.0, 0.86, 0.38))
    // The hand follows the knob round.
    let ky = 0.86 - 0.22 * std.f32.cos(lift) - 0.57 * std.f32.sin(lift)
    let kz = 0.38 - 0.22 * std.f32.sin(lift) + 0.57 * std.f32.cos(lift)
    let go = v3(1.33 + back - 0.45, ky + 0.95, kz - 0.10)
    let reach = key1(f, {{[[.52,0],[.585,1],[.84,1],[.93,0]]}})
    let turn = key1(f, {{[[.52,0],[.585,.5],[.84,.5],[.93,0]]}})
    swivel(mut o, RIGHT, times(go, reach), v3(turn, 0.0, turn * 0.7), v3(0.1, -1.05, 0.55))
    o[7] = low + (1.0 - low) * key1(f, {{[[.78,0],[.97,1]]}})
    hold_at(mut o,
        v3(key1(f, {{[[0,0],[.13,-.8],[.52,-.8],[1,0]]}}), key1(f, {{[[0,0],[.13,1.4],[.52,1.3],[.62,.3],[1,0]]}}) + bump(f, 0.485, 0.54) * 0.18, key1(f, {{[[.68,0],[.70,.25],[.80,0]]}})),
        v3(key1(f, {{[[0,0],[.13,.80],[.50,.76],[.60,-.24],[.84,-.24],[1,0]]}}), key1(f, {{[[0,0],[.13,.30],[.5,.30],[.62,.05],[1,0]]}}), key1(f, {{[[0,0],[.13,.30],[.50,.28],[.60,.06],[1,0]]}}) + bump(f, 0.485, 0.54) * 0.06 - bump(f, 0.78, 0.84) * 0.03))
}

/// The sounds of a reload: gun, moment, which part of `synth` to play.
const BEAT: [f32; {{BEATN}}] = {{BEATS}}

/// Which sound falls between two moments of a reload, or 99.
pub fn beat(gun: u32, from: f32, to: f32) -> u32 {
    let i: u64 = 0
    while i < BEAT.len() {
        if BEAT[i] == gun.to_f32() && BEAT[i + 1] > from && BEAT[i + 1] <= to { return BEAT[i + 2].to_u32() }
        i += 3
    }
    99
}

test "every reload ends the way it began, with a full tank" {
    let a: [f32; 144] = [0.0; 144]
    let b: [f32; 144] = [0.0; 144]
    for g in 0..6u64 {
        reload(mut a, g, 0.0, 0.1)
        reload(mut b, g, 0.9999, 0.1)
        assert b[6] == 1.0
        for i in 10..94u64 {
            if i != 21 && i != 45 { assert std.f32.abs(a[i] - b[i]) < 0.02 }
        }
    }
}
