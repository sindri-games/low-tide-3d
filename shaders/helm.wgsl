// The hub and handgrips are a separate rotating child of the bridge.
// Local coordinates stay relative to the hull through a camera roll.
fn sprite_shader(input: SpriteShaderInput) -> vec4f {
    let p = input.local_uv * 2. - 1.;
    let r = length(p);
    let angle = atan2(p.y,p.x);
    let spoke = abs(sin(angle*4.));
    let handle = (1.-smoothstep(.21,.32,spoke))*(1.-smoothstep(.95,1.,r));
    let ring = 1.-smoothstep(.70,.73,r);
    let mask = max(handle,ring);
    let art = sample_sprite((vec2f(552.,268.)+p*96.)/vec2f(1106.,1422.));
    let backing = vec3f(.036,.024,.018) + .025 * smoothstep(.7,.96,r);
    return vec4f(mix(backing,art.rgb,mask),1.-smoothstep(.98,1.,r));
}
