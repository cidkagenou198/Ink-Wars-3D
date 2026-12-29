# The cannon from the Blender model takes the place of the one built from simple shapes, which stays as a stand-in until it has loaded.
r("@@FOLKJS@@\n","@@FOLKJS@@\n@@CANNJS@@\n")
r('<script id="folk1" type="application/octet-stream">@@ASH@@</script>','<script id="folk1" type="application/octet-stream">@@ASH@@</script>\n<script id="cann" type="application/octet-stream">@@CANN@@</script>')
r("CREW=troupe(gl,coarse?2048:4096)","CREW=troupe(gl,coarse?2048:4096);FORGE=foundry(gl,coarse?512:768)")
r("YARD=null,CREW=null,SHOW=null;","YARD=null,CREW=null,SHOW=null,FORGE=null;")
r("    YARD.draw(6,{lod:","    if(FORGE?.ready){FORGE.draw({lod:q[1]>130?2:q[1]>(rich?80:42)?1:0,VP,M,nt:night?1:0,eye:[x,y,z],L:SUNL,parts:[R,T],fill:f,team:o?o>4?1:0:null,tilt:unit(spin(mm(M,T),[0,1,0])),far:[W,H],Z:dbuf,now});continue}\n    YARD.draw(6,{lod:")
r("await wait(0)}for(const i of [hero,1-hero])","await wait(0)}if(FORGE)try{await unpackCannon();await FORGE.load()}catch(e){console.warn(e)}for(const i of [hero,1-hero])")
# he stands and looks from a little further back, behind the radio
r("Math.sin(yaw)*13));","Math.sin(yaw)*15.5));");r("Math.cos(yaw)*13));y=15.2;","Math.cos(yaw)*15.5));y=16.2;")
