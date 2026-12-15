// Cloud cover and windblown glints, locked to the seabed.
fn hash(p:vec2f) -> f32 {
    let a = fract(vec3f(p.xyx)*.1031);
    let b = a + dot(a, a.yzx+33.33);
    return fract((b.x+b.y)*b.z);
}
fn noise(q:vec2f) -> f32 {
    let i=floor(q);
    let u=smoothstep(vec2f(0.),vec2f(1.),fract(q));
    return mix(mix(hash(i),hash(i+vec2f(1.,0.)),u.x),
               mix(hash(i+vec2f(0.,1.)),hash(i+1.),u.x),u.y);
}
fn sprite_shader(input: SpriteShaderInput)->vec4f {
    let world=input.world_position.xy;
    let p=(world-vec2f(.55,.18)*input.time)*vec2f(.09,.14);
    let m=noise(p)*.53+noise(2.3*p)*.27+noise(5.4*p)*.14+noise(10.9*p)*.06;
    let cover=smoothstep(.28,.76,m);
    let s=(world-vec2f(1.4,.24)*input.time)*vec2f(.75,1.6);
    let fleck=hash(floor(s));
    let d=fract(s)-vec2f(.5, .2+.6*fleck);
    let sparkle=step(.91,fleck)*(1.-smoothstep(0.,.08,length(d*vec2f(1.,2.))))*
        (.5+.5*sin(input.time*2.+fleck*127.));
    // Old high-water marks. The contour breaks into flecks of salt
    // on the dry side and long scallops of darker silt on the other.
    let w=world*vec2f(.115,.185);
    let scuff=noise(w*7.1);
    let f=.53*noise(w)+.25*noise(w*2.32)+.13*scuff+.06*noise(w*16.3)+.03*noise(w*39.2);
    let veins=smoothstep(.58,.61,f)+.38*smoothstep(.49,.52,f);
    let fringe=(1.-smoothstep(.003,.019,abs(f-.585)))*smoothstep(.2,.65,scuff);
    let eddy=.5+.5*sin(f*12.+world.y*12.+world.x*4.);
    let streak=smoothstep(.7,1.,eddy)*smoothstep(.44,.82,scuff);
    let soft=smoothstep(.36,.73,noise(w*1.33+43.));
    let sand=mix(vec3f(.54,.21,.09),vec3f(.10,.28,.27),soft);
    let depth=.035+.25*veins+.13*streak+.29*cover;
    let ink=mix(sand,vec3f(.038,.075,.11),.29*cover/depth);
    let glint=.48*fringe+.55*sparkle;
    return vec4f(mix(ink,vec3f(1.,.91,.64),min(1.,glint*1.65)),max(depth,glint));
}
