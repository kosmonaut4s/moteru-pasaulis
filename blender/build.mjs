import {build} from '/home/claude/f/node_modules/esbuild/lib/main.js';
await build({entryPoints:['/home/claude/b3d/sodas3d.src.js'],bundle:true,minify:true,format:'iife',globalName:'Sodas3D',outfile:'/home/claude/mp/js/sodas3d.js',alias:{'three/examples':'/home/claude/f/th/package/examples','three':'/home/claude/f/th/package/build/three.module.js'},legalComments:'eof',target:'es2020'});
