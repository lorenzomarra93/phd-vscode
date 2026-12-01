{
 "patcher": {
  "fileversion": 1,
  "appversion": {
   "major": 8,
   "minor": 6,
   "revision": 0,
   "architecture": "x64",
   "modernui": 1
  },
  "classnamespace": "box",
  "rect": [
   80,
   80,
   1500,
   700
  ],
  "openrect": [
   0,
   0,
   0,
   169
  ],
  "openinpresentation": 1,
  "default_fontsize": 10.0,
  "default_fontface": 0,
  "default_fontname": "Arial Bold",
  "gridsize": [
   8,
   8
  ],
  "devicewidth": 0,
  "description": "Looper a velocit\u00e0 variabile di Benny (James Holden)",
  "boxes": [
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ vsl.looper.buf 32000 2",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      40,
      20,
      296,
      22
     ],
     "id": "obj-1"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "gen~",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "signal",
      "signal"
     ],
     "patching_rect": [
      40,
      420,
      120,
      22
     ],
     "patcher": {
      "fileversion": 1,
      "appversion": {
       "major": 9,
       "minor": 0,
       "revision": 9,
       "architecture": "x64",
       "modernui": 1
      },
      "classnamespace": "dsp.gen",
      "rect": [
       134.0,
       134.0,
       1061.0,
       595.0
      ],
      "gridsize": [
       15.0,
       15.0
      ],
      "boxes": [
       {
        "box": {
         "id": "obj-7",
         "maxclass": "newobj",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          515.0,
          662.0,
          35.0,
          22.0
         ],
         "text": "out 2"
        }
       },
       {
        "box": {
         "id": "obj-1",
         "maxclass": "newobj",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          3.0,
          4.0,
          28.0,
          22.0
         ],
         "text": "in 1"
        }
       },
       {
        "box": {
         "id": "obj-2",
         "maxclass": "newobj",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          813.0,
          4.0,
          28.0,
          22.0
         ],
         "text": "in 2"
        }
       },
       {
        "box": {
         "code": "// Benny \"fx.varispeed.looper\" (James Holden, Hippocratic License 3.0), ispirato a softcut di monome norns,\n// estratto come effetto Max for Live. Modifiche rispetto all'originale:\n//  - buffer proprio del device (prima: \"Waves.1\" di Benny);\n//  - parametri come Param (prima: peek dal voice_parameter_buffer), aggiornati a ogni vettore come prima;\n//  - aggiunti: freeze (record 0, preserve 1), stop con dissolvenza (stp), dissolvenza in ms.\n// Il motore di lettura/scrittura con dissolvenze in pi\u00f9 fasi \u00e8 invariato.\nBuffer buff(\"vsl.looper.buf\");\n\nHistory current_position(0);\nHistory next_position(0);\nHistory current_read(0);\nHistory current_write(0);\nHistory playing(0);\n\nHistory slowcounter(0);\nHistory channel,rate,rinv,start(0),end(1000000),looplen(1000000),enabled(0),record,preserve,xfade,ixfade,modein2;\nHistory length(0),ilength(0),before_end,before_start;\nHistory posmod_last(0), last_write(0);\nHistory fade_offset(0), fade_stage(0), fade_count(0);\n\nHistory r_level(0), r2_level(0), w_level(0), w2_level(0), w_p(1), w2_p(1);\nHistory ixr, ixw, ixw2, write_enable(0);\nHistory ixp(0);\n\nHistory ot(-1), oj(-1), os(-1);\n\nParam channel_p(0, min=0, max=1);      // canale del buffer (0 = sinistro, 1 = destro)\nParam rate_p(1, min=-16, max=16);      // velocit\u00e0 di lettura/scrittura\nParam start_p(0, min=0, max=1);        // inizio del loop (frazione del buffer)\nParam end_p(0.25, min=0, max=1);       // fine del loop\nParam loop_on(1, min=0, max=1);        // loop attivo\nParam rec_p(1, min=0, max=1);          // livello di registrazione\nParam pres_p(0, min=0, max=1);         // quanto del vecchio contenuto si conserva\nParam xf_ms(10, min=1, max=100);       // dissolvenza dei salti, ms\nParam freeze(0, min=0, max=1);         // congela: record 0, preserve 1\nParam tr(-1);                          // riparti dall'inizio (cambia valore per attivare)\nParam ju(-1);                          // salta alla posizione in campioni\nParam stp(-1);                         // ferma con dissolvenza\n\nslowcounter-=1;\nif(slowcounter<0){ // una volta per vettore, come in Benny\n\tslowcounter=vectorsize;\n\tlength = dim(buff);\n\tilength = 1/length;\n\tchannel = floor(channel_p);\n\trate = rate_p;\n\tstart = floor(length * start_p);\n\tend = floor(length * end_p);\n\tif(end>=start){\n\t\tlooplen = end-start;\n\t}else{\n\t\tlooplen = length - start + end;\n\t}\n\toe=enabled;\n\tenabled = (loop_on>0.5);\n\tif(looplen==0){\n\t\tenabled=0;\n\t\tplaying=0;\n\t}\n\tif(enabled>oe) playing=1;\n\trecord = freeze ? 0 : rec_p;\n\tpreserve = freeze ? 1 : pres_p;\n\txfade = samplerate*0.001*xf_ms;\n\tif(xfade<10)xfade=10;\n\tixfade = 1/xfade;\n\tmodein2 = 0;\n\tbefore_end = end - xfade;\n\tif(before_end<0) before_end += length;\n\tbefore_start = start + 2 * xfade;\n\tif(before_start>length) before_start -= length;\n\tif((stp!=os)&&(fade_stage == 0)){\n\t\tos = stp;\n\t\tif(stp>-1 && playing){\n\t\t\tfade_stage = -3; fade_count = xfade;\n\t\t\tr_level = 1; w_level = 1; r2_level = 0; w2_level = 0;\n\t\t}\n\t}\n\tif(fade_stage == 0){\n\t\tif(tr!=ot){\n\t\t\tot = tr;\n\t\t\tif(tr>-1){\n\t\t\t\tif(playing){\n\t\t\t\t\tfade_offset = next_position - start;\n\t\t\t\t\tfade_stage = 0.5;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}else{\n\t\t\t\t\tplaying = 1;\n\t\t\t\t\tfade_offset = 0;\n\t\t\t\t\tfade_stage = 0.5;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}\n\t\t\t}\t\n\t\t}\n\t\tif(ju!=oj){\n\t\t\toj = ju;\n\t\t\tif(ju>-1){\n\t\t\t\tif(playing){\n\t\t\t\t\tfade_offset = next_position - ju;\n\t\t\t\t\tfade_stage = 0.5;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}else{\n\t\t\t\t\tplaying = 1;\n\t\t\t\t\tfade_offset = 0;\n\t\t\t\t\tfade_stage = 0.5;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}\n\t\t\t}\t\n\t\t}\n\t}\n\twrite_enable = (record>0) || (preserve<1);\n}\n\nws=0; fill=0;\ndiag = 0; \nif(playing){\n\tstep=0;\n\tr2=slide(rate,1024,2048);\n\tif(modein2==0){\n\t\tstep = r2 * (1+in2);\n\t\tposmod_last = 0;\n\t}else{\n\t\ti2l = in2 * length;\n\t\tstep = i2l - posmod_last;\n\t\tif(step>xfade){\n\t\t\tfade_offset = step;\n\t\t\tfade_stage = 0.5;\n\t\t\tfade_count = xfade;\n\t\t\tstep = 0;\n\t\t\t//set up a jump!\n\t\t}\n\t\tstep += r2;\n\t\tposmod_last = i2l;\n\t}\n\t\n\tnext_position += step;\n\tif(next_position>=length) next_position-=length;\n\tif(next_position<0) next_position+=length;\n\t\n\tnp_i = floor(next_position);\n\tdir = ((step>0)?1:-1);\n\tnp_i2 = np_i + dir;\n\t\n\tif(np_i2>=length)np_i2-=length;\n\tif(np_i2<0)np_i2+=length;\n\tnp_f = next_position - np_i;\n\t\n\tif(step<0) np_f = 1-np_f;\n\t\n\tif(fade_stage != 0){ // originale: > 0 (gli stadi negativi, cio\u00e8 la fermata con dissolvenza, non venivano mai eseguiti)\n\t\tfade_count = fade_count + 1;\n\t\tif(fade_count >= xfade){ //stage change\n\t\t\tfade_count = 0;\n\t\t\tfade_stage += 1;\t\t\t\n\t\t\tif(fade_stage==-2){\n\t\t\t\tixw = -ixfade;\t\t\n\t\t\t\tixr = -ixfade;\n\t\t\t\tixp = ixfade * (1 - preserve);\n\t\t\t}else if(fade_stage==-1){\n\t\t\t\tplaying = 0;\n\t\t\t\tfade_stage = 0;\n\t\t\t}else if(fade_stage > 4){\n\t\t\t\tfade_stage = 0;\n\t\t\t\tnext_position += fade_offset;\n\t\t\t\tif(next_position>=length) next_position-=length;\n\t\t\t\tif(next_position<0) next_position+=length;\n\t\t\t\tnp_i = floor(next_position);\n\t\t\t\tnp_f = next_position-np_i;\n\t\t\t\tcurrent_position += fade_offset;\n\t\t\t\tif(current_position>=length) current_position-=length;\n\t\t\t\tif(current_position<0) current_position+=length;\n\t\t\t\tnp_i2 = np_i + 1;//dir;\n\t\t\t\tif(np_i2>=length) np_i2-=length;\n\t\t\t\t//if(np_i2<0) np_i2+=length;\n\n\t\t\t\tfade_offset = 0;\n\t\t\t\tw_level = 1; //w2 _level;\n\t\t\t\tw2_level = 0;\n\t\t\t\tr_level = 1; //r2_level;\n\t\t\t\tr2_level = 0;\n\t\t\t\t//w2_p = 1;\n\t\t\t\tw_p = preserve;\n\t\t\t\t//swap read heads\n\t\t\t\t//swap write heads\n\t\t\t}else if(fade_stage > 3){\n\t\t\t\t//start write head 1 fade out / preserve->1 fade\n\t\t\t\tw_level = 1;\n\t\t\t\tixw = -ixfade;\n\t\t\t\tixp = ixfade * (1 - preserve);\n\t\t\t}else{//if it gets 2,3,it fires write2 fadein then read xfade.\n\t\t\t\t// if it gets 2.5 it fires both at once and moves on to the next stage.\n \t\t\t\tif(fade_stage > 2.4){\n\t\t\t\t\t//set read head 2 offset (same as write head 2 offset below)\n\t\t\t\t\t//start read head xfade\n\t\t\t\t\tr_level = 1;\n\t\t\t\t\tr2_level = 0;\n\t\t\t\t\tixr = -ixfade;\n\t\t\t\t}\n\t\t\t\tif((fade_stage > 1.9)&&(fade_stage < 2.6)){\n\t\t\t\t\t//set write head 2 offset (this is done when loop/jump triggered - fade_offset)\n\t\t\t\t\t//start write head 2 fade in / 1->preserve fade\n\t\t\t\t\tw_level = 1;\n\t\t\t\t\tw2_level = 0;\n\t\t\t\t\tr_level = 1;\n\t\t\t\t\tr2_level = 0;\n\t\t\t\t\tw2_p = 1;\n\t\t\t\t\tixw2 = ixfade;\n\t\t\t\t\tixp = -(1 - preserve) * ixfade;\n\t\t\t\t}\n\t\t\t}\n\t\t}\n\t\t//if(dir==-1)np_f = 1-np_f;\n\t\tcurrent_read = r_level * (peek(buff, np_i, channel)  * (1-np_f) + np_f*peek(buff, np_i2, channel));\n\n\t\tif(fade_stage<0){ //fade to halt\n\t\t\tw_level += ixw;\n\t\t\tr_level += ixr;\n\t\t\tw2_level+=ixw;\n\t\t\tr2_level+=ixr;\n\t\t\tw_level = max(w_level,0);\n\t\t\tw2_level = max(w2_level,0);\n\t\t\tr_level = max(r_level,0);\n\t\t\tr2_level = max(r2_level,0);\n\t\t\tw_p += ixp;\n\t\t\tw2_p = max(w_p, w2_p);\n\t\t}else if(fade_stage>3.4){\n\t\t\t//start write head 1 fade out / preserve->1 fade\n\t\t\tw_level += ixw;\n\t\t\tw_p += ixp;\t\t\t\t\n\t\t}else{\n \t\t\tif(fade_stage>2.4){\n\t\t\t\t//read head xfade\n\t\t\t\tr_level += ixr;\n\t\t\t\tr2_level -= ixr;\n\t\t\t}\n\t\t\tif((fade_stage>1.9)&&(fade_stage<2.6)){\n\t\t\t\tw2_level += ixw2;\n\t\t\t\tw2_p += ixp;\n\t\t\t\t// write head 2 fade in / preserve from 1 to value\n\t\t\t}\n\t\t}\t\t\t\n\t\tif(r2_level>0){\n\t\t\th2 = next_position + fade_offset;\n\t\t\tif(h2>=length) h2-=length;\n\t\t\tif(h2<0) h2+=length;\n\t\t\th2_i = floor(h2);\n\t\t\th2_i2 = h2_i + 1;//dir;\n\t\t\tif(h2_i2>=length)h2_i2-=length;\n\t\t\t//if(h2_i2<0)h2_i2+=length;\n\t\t\th2_f = h2 - h2_i;\n\t\t\t//if(dir==-1)h2_f = 1-h2_f;\n\t\t\t//current_read *= sqrt(r_level);\n\t\t\tcurrent_read += r2_level * (peek(buff, h2_i, channel) * (1-h2_f) + h2_f*peek(buff, h2_i2, channel));\n\t\t}\n\t}else{ // not in a fade stage\n\t\tw_p = preserve;\n\t\tw2_p = preserve;\n\t\t//if(dir==-1)np_f = 1-np_f;\n\t\tcurrent_read = (peek(buff, np_i, channel)) * (1-np_f) + np_f*(peek(buff, np_i2, channel));\n\t\tif(step<0){\n\t\t\tif((next_position<=before_start)&&!((start>end)&&(next_position>=start))){\n\t\t\t\tif(enabled){\n\t\t\t\t\tfade_offset = end + 2 * xfade - next_position; //looplen;\n\t\t\t\t\tif(fade_offset<0) fade_offset+=length;\n\t\t\t\t\tfade_stage = 1;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}else{\n\t\t\t\t\tfade_stage = -2; //fade out both reading and writing, then stop.\n\t\t\t\t}\n\t\t\t}\n\t\t}else{\n\t\t\tif((next_position>=before_end)&&!((start>end)&&(next_position>=start))){\n\t\t\t\tif(enabled){\n\t\t\t\t\tfade_offset = start - xfade - next_position;//-looplen;\n\t\t\t\t\tif(fade_offset>0)fade_offset-=length;\n\t\t\t\t\tfade_stage = 1;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}else{\n\t\t\t\t\tfade_stage = -2; //fade out both reading and writing, then stop.\n\t\t\t\t}\n\t\t\t}\n\t\t}\n\n\t}\t\n\t\n\tif(write_enable){\n\t\tcurrent_write += in1 * step * record; //this isn't the whole thing - if a written sample goes over the boundary into the next one then the overhang is carried over\n\t\t\n\t\tif(np_i != current_position){\n\t\t\tcarryover = dir * in1 * np_f * record;\n\t\t\tcurrent_write -= carryover;\n\t\t\tfill = abs(np_i-current_position);\n\n\t\t\tw = current_write;\n \t\t\t//if(abs(step)>1) w /= abs(step);\n\t\t\tif(fill<=1){\n\t\t\t\tif(fade_stage != 0){\n\t\t\t\t\th2 = current_position + fade_offset;\n\t\t\t\t\tif(h2>=length) h2-=length;\n\t\t\t\t\tif(h2<0) h2+=length;\n\t\t\t\t\th2_i = floor(h2);\n\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, w2_p);\n\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t}else{\n\t\t\t\t\tpoke(buff,w,current_position,channel,w_p);\n\t\t\t\t}\n\t\t\t}else{\n\t\t\t\tws = current_write/fill;\n\t\t\t\tcoeff = (ws - last_write) / abs(step);\n\t\t\t\tw = last_write;\n\t\t\t\t\n\t\t\t\tif(step>0){\n\t\t\t\t\tif(np_i>current_position){ //one for loop, as it hasn't wrapped\n\t\t\t\t\t\tif(fade_stage != 0){\n\t\t\t\t\t\t\tpg = -ixp/step;\n\t\t\t\t\t\t\tpo = w2_p;\n\t\t\t\t\t\t\th2_i = floor(current_position + fade_offset);\n\t\t\t\t\t\t\twhile(current_position<np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i>=length) h2_i-=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\th2_i+=1;\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t}\t\n\t\t\t\t\t\t}else{\t\n\t\t\t\t\t\t\twhile(current_position<np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}\n\t\t\t\t\t}else{ // this write wraps over the end of the loop, doing it like this saves a bunch of ifs\n\t\t\t\t\t\tif(fade_stage != 0){ // TWO writes during fade stages 1-3\n\t\t\t\t\t\t\t//could make this a bit more efficient by splitting out the second head\n\t\t\t\t\t\t\t//but omg that would be long\n\t\t\t\t\t\t\tpg = -ixp/step;\n\t\t\t\t\t\t\tpo = w2_p;\n\t\t\t\t\t\t\th2_i = floor(current_position + fade_offset);\n\t\t\t\t\t\t\twhile(current_position<=length){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i>=length) h2_i-=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t\th2_i+=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\tcurrent_position = 0;\n\t\t\t\t\t\t\twhile(current_position<np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i>=length) h2_i-=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t\th2_i+=1;\n\t\t\t\t\t\t\t}\t\n\t\t\t\t\t\t}else{\n\t\t\t\t\t\t\twhile(current_position<=length){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\tcurrent_position = 0;\n\t\t\t\t\t\t\twhile(current_position<np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}\t\t\t\t\t\t\n\t\t\t\t\t}\n\t\t\t\t}else{ //###### REVERSE WRITE\n\t\t\t\t\tif(np_i<current_position){ //one for loop, as it hasn't wrapped\n\t\t\t\t\t\tif(fade_stage != 0){\n\t\t\t\t\t\t\tpg = -ixp/step;\n\t\t\t\t\t\t\tpo = w2_p;\n\t\t\t\t\t\t\th2_i = floor(current_position + fade_offset);\n\t\t\t\t\t\t\tif(h2_i>=length)h2_i-=length;\n\t\t\t\t\t\t\twhile(current_position>np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i<0) h2_i+=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position -= 1;\n\t\t\t\t\t\t\t\th2_i -= 1;\n\t\t\t\t\t\t\t}\t\n\t\t\t\t\t\t}else{\n\t\t\t\t\t\t\twhile(current_position>np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}\t\t\t\t\t\n\t\t\t\t\t}else{\n\t\t\t\t\t\tif(fade_stage != 0){ // TWO writes during fade stages 1-3\n\t\t\t\t\t\t\tpg = -ixp/step;\n\t\t\t\t\t\t\tpo = w2_p;\n\t\t\t\t\t\t\th2_i = floor(current_position + fade_offset);\n\t\t\t\t\t\t\tif(h2_i>=length)h2_i-=length;\n\t\t\t\t\t\t\twhile(current_position>0){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i<0) h2_i+=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t\th2_i-=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\tcurrent_position = length-1;\n\t\t\t\t\t\t\twhile(current_position>np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i<0) h2_i+=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t\th2_i-=1;\n\t\t\t\t\t\t\t}\t\n\t\t\t\t\t\t}else{\n\t\t\t\t\t\t\twhile(current_position>0){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\tcurrent_position = length-1;\n\t\t\t\t\t\t\twhile(current_position>np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}\n\t\t\t\t\t}\t\t\t\n\t\t\t\t}\n\t\t\t}\n\t\t\tlast_write = w;\n\t\t\tcurrent_position = np_i;\n\t\t\tcurrent_write = carryover;\n\t\t}\n\t}else if(np_i != current_position){\n\t\tcurrent_position = np_i;\n\t\tcurrent_write = 0;\n\t\tlast_write = 0;\t\n\t}\n}\n\nout1 = current_read;\nout2 = current_position * ilength;\n//out3 = w_p;\n//out4 = preserve; //fade_stage / 5; //r2_level;\n",
         "fontface": 0,
         "fontname": "<Monospaced>",
         "fontsize": 12.0,
         "id": "obj-3",
         "maxclass": "codebox",
         "numinlets": 2,
         "numoutlets": 2,
         "outlettype": [
          "",
          ""
         ],
         "patching_rect": [
          3.0,
          32.0,
          790.0,
          592.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-4",
         "maxclass": "newobj",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          50.0,
          662.0,
          35.0,
          22.0
         ],
         "text": "out 1"
        }
       }
      ],
      "lines": [
       {
        "patchline": {
         "destination": [
          "obj-3",
          0
         ],
         "source": [
          "obj-1",
          0
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-3",
          1
         ],
         "source": [
          "obj-2",
          0
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-4",
          0
         ],
         "source": [
          "obj-3",
          0
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-7",
          0
         ],
         "source": [
          "obj-3",
          1
         ]
        }
       }
      ],
      "autosave": 0
     },
     "id": "obj-2"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "gen~",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "signal",
      "signal"
     ],
     "patching_rect": [
      260,
      420,
      120,
      22
     ],
     "patcher": {
      "fileversion": 1,
      "appversion": {
       "major": 9,
       "minor": 0,
       "revision": 9,
       "architecture": "x64",
       "modernui": 1
      },
      "classnamespace": "dsp.gen",
      "rect": [
       134.0,
       134.0,
       1061.0,
       595.0
      ],
      "gridsize": [
       15.0,
       15.0
      ],
      "boxes": [
       {
        "box": {
         "id": "obj-7",
         "maxclass": "newobj",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          515.0,
          662.0,
          35.0,
          22.0
         ],
         "text": "out 2"
        }
       },
       {
        "box": {
         "id": "obj-1",
         "maxclass": "newobj",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          3.0,
          4.0,
          28.0,
          22.0
         ],
         "text": "in 1"
        }
       },
       {
        "box": {
         "id": "obj-2",
         "maxclass": "newobj",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          813.0,
          4.0,
          28.0,
          22.0
         ],
         "text": "in 2"
        }
       },
       {
        "box": {
         "code": "// Benny \"fx.varispeed.looper\" (James Holden, Hippocratic License 3.0), ispirato a softcut di monome norns,\n// estratto come effetto Max for Live. Modifiche rispetto all'originale:\n//  - buffer proprio del device (prima: \"Waves.1\" di Benny);\n//  - parametri come Param (prima: peek dal voice_parameter_buffer), aggiornati a ogni vettore come prima;\n//  - aggiunti: freeze (record 0, preserve 1), stop con dissolvenza (stp), dissolvenza in ms.\n// Il motore di lettura/scrittura con dissolvenze in pi\u00f9 fasi \u00e8 invariato.\nBuffer buff(\"vsl.looper.buf\");\n\nHistory current_position(0);\nHistory next_position(0);\nHistory current_read(0);\nHistory current_write(0);\nHistory playing(0);\n\nHistory slowcounter(0);\nHistory channel,rate,rinv,start(0),end(1000000),looplen(1000000),enabled(0),record,preserve,xfade,ixfade,modein2;\nHistory length(0),ilength(0),before_end,before_start;\nHistory posmod_last(0), last_write(0);\nHistory fade_offset(0), fade_stage(0), fade_count(0);\n\nHistory r_level(0), r2_level(0), w_level(0), w2_level(0), w_p(1), w2_p(1);\nHistory ixr, ixw, ixw2, write_enable(0);\nHistory ixp(0);\n\nHistory ot(-1), oj(-1), os(-1);\n\nParam channel_p(0, min=0, max=1);      // canale del buffer (0 = sinistro, 1 = destro)\nParam rate_p(1, min=-16, max=16);      // velocit\u00e0 di lettura/scrittura\nParam start_p(0, min=0, max=1);        // inizio del loop (frazione del buffer)\nParam end_p(0.25, min=0, max=1);       // fine del loop\nParam loop_on(1, min=0, max=1);        // loop attivo\nParam rec_p(1, min=0, max=1);          // livello di registrazione\nParam pres_p(0, min=0, max=1);         // quanto del vecchio contenuto si conserva\nParam xf_ms(10, min=1, max=100);       // dissolvenza dei salti, ms\nParam freeze(0, min=0, max=1);         // congela: record 0, preserve 1\nParam tr(-1);                          // riparti dall'inizio (cambia valore per attivare)\nParam ju(-1);                          // salta alla posizione in campioni\nParam stp(-1);                         // ferma con dissolvenza\n\nslowcounter-=1;\nif(slowcounter<0){ // una volta per vettore, come in Benny\n\tslowcounter=vectorsize;\n\tlength = dim(buff);\n\tilength = 1/length;\n\tchannel = floor(channel_p);\n\trate = rate_p;\n\tstart = floor(length * start_p);\n\tend = floor(length * end_p);\n\tif(end>=start){\n\t\tlooplen = end-start;\n\t}else{\n\t\tlooplen = length - start + end;\n\t}\n\toe=enabled;\n\tenabled = (loop_on>0.5);\n\tif(looplen==0){\n\t\tenabled=0;\n\t\tplaying=0;\n\t}\n\tif(enabled>oe) playing=1;\n\trecord = freeze ? 0 : rec_p;\n\tpreserve = freeze ? 1 : pres_p;\n\txfade = samplerate*0.001*xf_ms;\n\tif(xfade<10)xfade=10;\n\tixfade = 1/xfade;\n\tmodein2 = 0;\n\tbefore_end = end - xfade;\n\tif(before_end<0) before_end += length;\n\tbefore_start = start + 2 * xfade;\n\tif(before_start>length) before_start -= length;\n\tif((stp!=os)&&(fade_stage == 0)){\n\t\tos = stp;\n\t\tif(stp>-1 && playing){\n\t\t\tfade_stage = -3; fade_count = xfade;\n\t\t\tr_level = 1; w_level = 1; r2_level = 0; w2_level = 0;\n\t\t}\n\t}\n\tif(fade_stage == 0){\n\t\tif(tr!=ot){\n\t\t\tot = tr;\n\t\t\tif(tr>-1){\n\t\t\t\tif(playing){\n\t\t\t\t\tfade_offset = next_position - start;\n\t\t\t\t\tfade_stage = 0.5;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}else{\n\t\t\t\t\tplaying = 1;\n\t\t\t\t\tfade_offset = 0;\n\t\t\t\t\tfade_stage = 0.5;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}\n\t\t\t}\t\n\t\t}\n\t\tif(ju!=oj){\n\t\t\toj = ju;\n\t\t\tif(ju>-1){\n\t\t\t\tif(playing){\n\t\t\t\t\tfade_offset = next_position - ju;\n\t\t\t\t\tfade_stage = 0.5;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}else{\n\t\t\t\t\tplaying = 1;\n\t\t\t\t\tfade_offset = 0;\n\t\t\t\t\tfade_stage = 0.5;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}\n\t\t\t}\t\n\t\t}\n\t}\n\twrite_enable = (record>0) || (preserve<1);\n}\n\nws=0; fill=0;\ndiag = 0; \nif(playing){\n\tstep=0;\n\tr2=slide(rate,1024,2048);\n\tif(modein2==0){\n\t\tstep = r2 * (1+in2);\n\t\tposmod_last = 0;\n\t}else{\n\t\ti2l = in2 * length;\n\t\tstep = i2l - posmod_last;\n\t\tif(step>xfade){\n\t\t\tfade_offset = step;\n\t\t\tfade_stage = 0.5;\n\t\t\tfade_count = xfade;\n\t\t\tstep = 0;\n\t\t\t//set up a jump!\n\t\t}\n\t\tstep += r2;\n\t\tposmod_last = i2l;\n\t}\n\t\n\tnext_position += step;\n\tif(next_position>=length) next_position-=length;\n\tif(next_position<0) next_position+=length;\n\t\n\tnp_i = floor(next_position);\n\tdir = ((step>0)?1:-1);\n\tnp_i2 = np_i + dir;\n\t\n\tif(np_i2>=length)np_i2-=length;\n\tif(np_i2<0)np_i2+=length;\n\tnp_f = next_position - np_i;\n\t\n\tif(step<0) np_f = 1-np_f;\n\t\n\tif(fade_stage != 0){ // originale: > 0 (gli stadi negativi, cio\u00e8 la fermata con dissolvenza, non venivano mai eseguiti)\n\t\tfade_count = fade_count + 1;\n\t\tif(fade_count >= xfade){ //stage change\n\t\t\tfade_count = 0;\n\t\t\tfade_stage += 1;\t\t\t\n\t\t\tif(fade_stage==-2){\n\t\t\t\tixw = -ixfade;\t\t\n\t\t\t\tixr = -ixfade;\n\t\t\t\tixp = ixfade * (1 - preserve);\n\t\t\t}else if(fade_stage==-1){\n\t\t\t\tplaying = 0;\n\t\t\t\tfade_stage = 0;\n\t\t\t}else if(fade_stage > 4){\n\t\t\t\tfade_stage = 0;\n\t\t\t\tnext_position += fade_offset;\n\t\t\t\tif(next_position>=length) next_position-=length;\n\t\t\t\tif(next_position<0) next_position+=length;\n\t\t\t\tnp_i = floor(next_position);\n\t\t\t\tnp_f = next_position-np_i;\n\t\t\t\tcurrent_position += fade_offset;\n\t\t\t\tif(current_position>=length) current_position-=length;\n\t\t\t\tif(current_position<0) current_position+=length;\n\t\t\t\tnp_i2 = np_i + 1;//dir;\n\t\t\t\tif(np_i2>=length) np_i2-=length;\n\t\t\t\t//if(np_i2<0) np_i2+=length;\n\n\t\t\t\tfade_offset = 0;\n\t\t\t\tw_level = 1; //w2 _level;\n\t\t\t\tw2_level = 0;\n\t\t\t\tr_level = 1; //r2_level;\n\t\t\t\tr2_level = 0;\n\t\t\t\t//w2_p = 1;\n\t\t\t\tw_p = preserve;\n\t\t\t\t//swap read heads\n\t\t\t\t//swap write heads\n\t\t\t}else if(fade_stage > 3){\n\t\t\t\t//start write head 1 fade out / preserve->1 fade\n\t\t\t\tw_level = 1;\n\t\t\t\tixw = -ixfade;\n\t\t\t\tixp = ixfade * (1 - preserve);\n\t\t\t}else{//if it gets 2,3,it fires write2 fadein then read xfade.\n\t\t\t\t// if it gets 2.5 it fires both at once and moves on to the next stage.\n \t\t\t\tif(fade_stage > 2.4){\n\t\t\t\t\t//set read head 2 offset (same as write head 2 offset below)\n\t\t\t\t\t//start read head xfade\n\t\t\t\t\tr_level = 1;\n\t\t\t\t\tr2_level = 0;\n\t\t\t\t\tixr = -ixfade;\n\t\t\t\t}\n\t\t\t\tif((fade_stage > 1.9)&&(fade_stage < 2.6)){\n\t\t\t\t\t//set write head 2 offset (this is done when loop/jump triggered - fade_offset)\n\t\t\t\t\t//start write head 2 fade in / 1->preserve fade\n\t\t\t\t\tw_level = 1;\n\t\t\t\t\tw2_level = 0;\n\t\t\t\t\tr_level = 1;\n\t\t\t\t\tr2_level = 0;\n\t\t\t\t\tw2_p = 1;\n\t\t\t\t\tixw2 = ixfade;\n\t\t\t\t\tixp = -(1 - preserve) * ixfade;\n\t\t\t\t}\n\t\t\t}\n\t\t}\n\t\t//if(dir==-1)np_f = 1-np_f;\n\t\tcurrent_read = r_level * (peek(buff, np_i, channel)  * (1-np_f) + np_f*peek(buff, np_i2, channel));\n\n\t\tif(fade_stage<0){ //fade to halt\n\t\t\tw_level += ixw;\n\t\t\tr_level += ixr;\n\t\t\tw2_level+=ixw;\n\t\t\tr2_level+=ixr;\n\t\t\tw_level = max(w_level,0);\n\t\t\tw2_level = max(w2_level,0);\n\t\t\tr_level = max(r_level,0);\n\t\t\tr2_level = max(r2_level,0);\n\t\t\tw_p += ixp;\n\t\t\tw2_p = max(w_p, w2_p);\n\t\t}else if(fade_stage>3.4){\n\t\t\t//start write head 1 fade out / preserve->1 fade\n\t\t\tw_level += ixw;\n\t\t\tw_p += ixp;\t\t\t\t\n\t\t}else{\n \t\t\tif(fade_stage>2.4){\n\t\t\t\t//read head xfade\n\t\t\t\tr_level += ixr;\n\t\t\t\tr2_level -= ixr;\n\t\t\t}\n\t\t\tif((fade_stage>1.9)&&(fade_stage<2.6)){\n\t\t\t\tw2_level += ixw2;\n\t\t\t\tw2_p += ixp;\n\t\t\t\t// write head 2 fade in / preserve from 1 to value\n\t\t\t}\n\t\t}\t\t\t\n\t\tif(r2_level>0){\n\t\t\th2 = next_position + fade_offset;\n\t\t\tif(h2>=length) h2-=length;\n\t\t\tif(h2<0) h2+=length;\n\t\t\th2_i = floor(h2);\n\t\t\th2_i2 = h2_i + 1;//dir;\n\t\t\tif(h2_i2>=length)h2_i2-=length;\n\t\t\t//if(h2_i2<0)h2_i2+=length;\n\t\t\th2_f = h2 - h2_i;\n\t\t\t//if(dir==-1)h2_f = 1-h2_f;\n\t\t\t//current_read *= sqrt(r_level);\n\t\t\tcurrent_read += r2_level * (peek(buff, h2_i, channel) * (1-h2_f) + h2_f*peek(buff, h2_i2, channel));\n\t\t}\n\t}else{ // not in a fade stage\n\t\tw_p = preserve;\n\t\tw2_p = preserve;\n\t\t//if(dir==-1)np_f = 1-np_f;\n\t\tcurrent_read = (peek(buff, np_i, channel)) * (1-np_f) + np_f*(peek(buff, np_i2, channel));\n\t\tif(step<0){\n\t\t\tif((next_position<=before_start)&&!((start>end)&&(next_position>=start))){\n\t\t\t\tif(enabled){\n\t\t\t\t\tfade_offset = end + 2 * xfade - next_position; //looplen;\n\t\t\t\t\tif(fade_offset<0) fade_offset+=length;\n\t\t\t\t\tfade_stage = 1;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}else{\n\t\t\t\t\tfade_stage = -2; //fade out both reading and writing, then stop.\n\t\t\t\t}\n\t\t\t}\n\t\t}else{\n\t\t\tif((next_position>=before_end)&&!((start>end)&&(next_position>=start))){\n\t\t\t\tif(enabled){\n\t\t\t\t\tfade_offset = start - xfade - next_position;//-looplen;\n\t\t\t\t\tif(fade_offset>0)fade_offset-=length;\n\t\t\t\t\tfade_stage = 1;\n\t\t\t\t\tfade_count = xfade;\n\t\t\t\t}else{\n\t\t\t\t\tfade_stage = -2; //fade out both reading and writing, then stop.\n\t\t\t\t}\n\t\t\t}\n\t\t}\n\n\t}\t\n\t\n\tif(write_enable){\n\t\tcurrent_write += in1 * step * record; //this isn't the whole thing - if a written sample goes over the boundary into the next one then the overhang is carried over\n\t\t\n\t\tif(np_i != current_position){\n\t\t\tcarryover = dir * in1 * np_f * record;\n\t\t\tcurrent_write -= carryover;\n\t\t\tfill = abs(np_i-current_position);\n\n\t\t\tw = current_write;\n \t\t\t//if(abs(step)>1) w /= abs(step);\n\t\t\tif(fill<=1){\n\t\t\t\tif(fade_stage != 0){\n\t\t\t\t\th2 = current_position + fade_offset;\n\t\t\t\t\tif(h2>=length) h2-=length;\n\t\t\t\t\tif(h2<0) h2+=length;\n\t\t\t\t\th2_i = floor(h2);\n\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, w2_p);\n\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t}else{\n\t\t\t\t\tpoke(buff,w,current_position,channel,w_p);\n\t\t\t\t}\n\t\t\t}else{\n\t\t\t\tws = current_write/fill;\n\t\t\t\tcoeff = (ws - last_write) / abs(step);\n\t\t\t\tw = last_write;\n\t\t\t\t\n\t\t\t\tif(step>0){\n\t\t\t\t\tif(np_i>current_position){ //one for loop, as it hasn't wrapped\n\t\t\t\t\t\tif(fade_stage != 0){\n\t\t\t\t\t\t\tpg = -ixp/step;\n\t\t\t\t\t\t\tpo = w2_p;\n\t\t\t\t\t\t\th2_i = floor(current_position + fade_offset);\n\t\t\t\t\t\t\twhile(current_position<np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i>=length) h2_i-=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\th2_i+=1;\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t}\t\n\t\t\t\t\t\t}else{\t\n\t\t\t\t\t\t\twhile(current_position<np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}\n\t\t\t\t\t}else{ // this write wraps over the end of the loop, doing it like this saves a bunch of ifs\n\t\t\t\t\t\tif(fade_stage != 0){ // TWO writes during fade stages 1-3\n\t\t\t\t\t\t\t//could make this a bit more efficient by splitting out the second head\n\t\t\t\t\t\t\t//but omg that would be long\n\t\t\t\t\t\t\tpg = -ixp/step;\n\t\t\t\t\t\t\tpo = w2_p;\n\t\t\t\t\t\t\th2_i = floor(current_position + fade_offset);\n\t\t\t\t\t\t\twhile(current_position<=length){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i>=length) h2_i-=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t\th2_i+=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\tcurrent_position = 0;\n\t\t\t\t\t\t\twhile(current_position<np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i>=length) h2_i-=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t\th2_i+=1;\n\t\t\t\t\t\t\t}\t\n\t\t\t\t\t\t}else{\n\t\t\t\t\t\t\twhile(current_position<=length){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\tcurrent_position = 0;\n\t\t\t\t\t\t\twhile(current_position<np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position+=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}\t\t\t\t\t\t\n\t\t\t\t\t}\n\t\t\t\t}else{ //###### REVERSE WRITE\n\t\t\t\t\tif(np_i<current_position){ //one for loop, as it hasn't wrapped\n\t\t\t\t\t\tif(fade_stage != 0){\n\t\t\t\t\t\t\tpg = -ixp/step;\n\t\t\t\t\t\t\tpo = w2_p;\n\t\t\t\t\t\t\th2_i = floor(current_position + fade_offset);\n\t\t\t\t\t\t\tif(h2_i>=length)h2_i-=length;\n\t\t\t\t\t\t\twhile(current_position>np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i<0) h2_i+=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position -= 1;\n\t\t\t\t\t\t\t\th2_i -= 1;\n\t\t\t\t\t\t\t}\t\n\t\t\t\t\t\t}else{\n\t\t\t\t\t\t\twhile(current_position>np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}\t\t\t\t\t\n\t\t\t\t\t}else{\n\t\t\t\t\t\tif(fade_stage != 0){ // TWO writes during fade stages 1-3\n\t\t\t\t\t\t\tpg = -ixp/step;\n\t\t\t\t\t\t\tpo = w2_p;\n\t\t\t\t\t\t\th2_i = floor(current_position + fade_offset);\n\t\t\t\t\t\t\tif(h2_i>=length)h2_i-=length;\n\t\t\t\t\t\t\twhile(current_position>0){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i<0) h2_i+=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t\th2_i-=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\tcurrent_position = length-1;\n\t\t\t\t\t\t\twhile(current_position>np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpo += pg;\n\t\t\t\t\t\t\t\tif(h2_i<0) h2_i+=length;\n\t\t\t\t\t\t\t\tpoke(buff,w*w2_level,h2_i,channel, po);\n\t\t\t\t\t\t\t\tpoke(buff,w*w_level,current_position,channel,w_p);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t\th2_i-=1;\n\t\t\t\t\t\t\t}\t\n\t\t\t\t\t\t}else{\n\t\t\t\t\t\t\twhile(current_position>0){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\tcurrent_position = length-1;\n\t\t\t\t\t\t\twhile(current_position>np_i){\n\t\t\t\t\t\t\t\tw += coeff;\n\t\t\t\t\t\t\t\tpoke(buff,w,current_position,channel,preserve);\n\t\t\t\t\t\t\t\tcurrent_position-=1;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}\n\t\t\t\t\t}\t\t\t\n\t\t\t\t}\n\t\t\t}\n\t\t\tlast_write = w;\n\t\t\tcurrent_position = np_i;\n\t\t\tcurrent_write = carryover;\n\t\t}\n\t}else if(np_i != current_position){\n\t\tcurrent_position = np_i;\n\t\tcurrent_write = 0;\n\t\tlast_write = 0;\t\n\t}\n}\n\nout1 = current_read;\nout2 = current_position * ilength;\n//out3 = w_p;\n//out4 = preserve; //fade_stage / 5; //r2_level;\n",
         "fontface": 0,
         "fontname": "<Monospaced>",
         "fontsize": 12.0,
         "id": "obj-3",
         "maxclass": "codebox",
         "numinlets": 2,
         "numoutlets": 2,
         "outlettype": [
          "",
          ""
         ],
         "patching_rect": [
          3.0,
          32.0,
          790.0,
          592.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-4",
         "maxclass": "newobj",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          50.0,
          662.0,
          35.0,
          22.0
         ],
         "text": "out 1"
        }
       }
      ],
      "lines": [
       {
        "patchline": {
         "destination": [
          "obj-3",
          0
         ],
         "source": [
          "obj-1",
          0
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-3",
          1
         ],
         "source": [
          "obj-2",
          0
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-4",
          0
         ],
         "source": [
          "obj-3",
          0
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-7",
          0
         ],
         "source": [
          "obj-3",
          1
         ]
        }
       }
      ],
      "autosave": 0
     },
     "id": "obj-3"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess channel_p 1",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      260,
      380,
      206,
      22
     ],
     "id": "obj-4"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "plugin~ 1 2",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "signal",
      "signal"
     ],
     "patching_rect": [
      40,
      340,
      125,
      22
     ],
     "id": "obj-5"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "plugout~ 1 2",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "signal",
      "signal"
     ],
     "patching_rect": [
      40,
      600,
      134,
      22
     ],
     "id": "obj-6"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      40,
      480,
      44,
      22
     ],
     "id": "obj-7"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      120,
      480,
      44,
      22
     ],
     "id": "obj-8"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      260,
      480,
      44,
      22
     ],
     "id": "obj-9"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      340,
      480,
      44,
      22
     ],
     "id": "obj-10"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "line~",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "signal",
      "bang"
     ],
     "patching_rect": [
      480,
      520,
      71,
      22
     ],
     "id": "obj-11"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "line~",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "signal",
      "bang"
     ],
     "patching_rect": [
      560,
      520,
      71,
      22
     ],
     "id": "obj-12"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "snapshot~ 40",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      40,
      520,
      134,
      22
     ],
     "id": "obj-13"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "orientation": 1,
     "size": 1.0,
     "floatoutput": 1,
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      40,
      560,
      240,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      150,
      300,
      10
     ],
     "ignoreclick": 1,
     "id": "obj-14"
    }
   },
   {
    "box": {
     "maxclass": "live.comment",
     "text": "Benny varispeed looper (James Holden) \u00b7 ispirato a softcut \u00b7 Hippocratic License 3.0",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1320,
      140,
      260,
      26
     ],
     "presentation": 1,
     "presentation_rect": [
      320,
      140,
      260,
      26
     ],
     "fontsize": 8.5,
     "id": "obj-15"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Rate",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      500,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Rate",
       "parameter_shortname": "rate",
       "parameter_type": 0,
       "parameter_mmin": -4.0,
       "parameter_mmax": 4.0,
       "parameter_initial": [
        1.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-16"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Loop Start",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      560,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      60,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Loop Start",
       "parameter_shortname": "start",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-17"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Loop End",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      620,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      112,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Loop End",
       "parameter_shortname": "end",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        25.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-18"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Record",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      680,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      164,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Record",
       "parameter_shortname": "record",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        1.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-19"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Preserve",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      740,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      216,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Preserve",
       "parameter_shortname": "preserve",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-20"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Crossfade",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      800,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      268,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Crossfade",
       "parameter_shortname": "xfade",
       "parameter_type": 0,
       "parameter_mmin": 1.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        10.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 2,
       "parameter_exponent": 2.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-21"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Dry",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      860,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      320,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Dry",
       "parameter_shortname": "dry",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        1.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-22"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Wet",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      920,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      372,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Wet",
       "parameter_shortname": "wet",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        1.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-23"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend rate_p",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      500,
      120,
      152,
      22
     ],
     "id": "obj-24"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend rec_p",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      680,
      120,
      143,
      22
     ],
     "id": "obj-25"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend pres_p",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      740,
      150,
      152,
      22
     ],
     "id": "obj-26"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend xf_ms",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      800,
      120,
      143,
      22
     ],
     "id": "obj-27"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      560,
      150,
      80,
      22
     ],
     "id": "obj-28"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend start_p",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      560,
      180,
      161,
      22
     ],
     "id": "obj-29"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      620,
      150,
      80,
      22
     ],
     "id": "obj-30"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend end_p",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      620,
      180,
      143,
      22
     ],
     "id": "obj-31"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "text": "$1 20",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      860,
      480,
      65,
      22
     ],
     "id": "obj-32"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "text": "$1 20",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      920,
      480,
      65,
      22
     ],
     "id": "obj-33"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Loop",
     "text": "loop",
     "texton": "loop",
     "mode": 1,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      500,
      230,
      52,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      66,
      52,
      18
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Loop",
       "parameter_shortname": "Loop",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        1.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-34"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Freeze",
     "text": "freeze",
     "texton": "freeze",
     "mode": 1,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      560,
      230,
      60,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      64,
      66,
      60,
      18
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Freeze",
       "parameter_shortname": "Freeze",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-35"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend loop_on",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      500,
      270,
      161,
      22
     ],
     "id": "obj-36"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend freeze",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      560,
      300,
      152,
      22
     ],
     "id": "obj-37"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Play",
     "text": "play",
     "texton": "play",
     "mode": 0,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      640,
      230,
      44,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      128,
      66,
      44,
      18
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Play",
       "parameter_shortname": "Play",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-38"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Stop",
     "text": "stop",
     "texton": "stop",
     "mode": 0,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      700,
      230,
      44,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      176,
      66,
      44,
      18
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Stop",
       "parameter_shortname": "Stop",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-39"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "sel 1",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "bang",
      ""
     ],
     "patching_rect": [
      640,
      270,
      71,
      22
     ],
     "id": "obj-40"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "counter",
     "numinlets": 5,
     "numoutlets": 4,
     "outlettype": [
      "int",
      "",
      "",
      "int"
     ],
     "patching_rect": [
      640,
      300,
      89,
      22
     ],
     "id": "obj-41"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend tr",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      640,
      330,
      116,
      22
     ],
     "id": "obj-42"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "sel 1",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "bang",
      ""
     ],
     "patching_rect": [
      700,
      270,
      71,
      22
     ],
     "id": "obj-43"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "counter",
     "numinlets": 5,
     "numoutlets": 4,
     "outlettype": [
      "int",
      "",
      "",
      "int"
     ],
     "patching_rect": [
      700,
      300,
      89,
      22
     ],
     "id": "obj-44"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend stp",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      700,
      330,
      125,
      22
     ],
     "id": "obj-45"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Half",
     "text": "\u00bd",
     "texton": "\u00bd",
     "mode": 0,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      760,
      230,
      44,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      224,
      66,
      44,
      18
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Half",
       "parameter_shortname": "Half",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-46"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "sel 1",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "bang",
      ""
     ],
     "patching_rect": [
      760,
      270,
      71,
      22
     ],
     "id": "obj-47"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "f 1.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      760,
      330,
      62,
      22
     ],
     "id": "obj-48"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "* 0.5",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      760,
      360,
      71,
      22
     ],
     "id": "obj-49"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "clip -4. 4.",
     "numinlets": 3,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      760,
      390,
      125,
      22
     ],
     "id": "obj-50"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Double",
     "text": "\u00d72",
     "texton": "\u00d72",
     "mode": 0,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      820,
      230,
      44,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      272,
      66,
      44,
      18
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Double",
       "parameter_shortname": "Double",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-51"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "sel 1",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "bang",
      ""
     ],
     "patching_rect": [
      820,
      270,
      71,
      22
     ],
     "id": "obj-52"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "f 1.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      820,
      330,
      62,
      22
     ],
     "id": "obj-53"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "* 2.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      820,
      360,
      62,
      22
     ],
     "id": "obj-54"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "clip -4. 4.",
     "numinlets": 3,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      820,
      390,
      125,
      22
     ],
     "id": "obj-55"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Reverse",
     "text": "rev",
     "texton": "rev",
     "mode": 0,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      880,
      230,
      44,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      320,
      66,
      44,
      18
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Reverse",
       "parameter_shortname": "Reverse",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-56"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "sel 1",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "bang",
      ""
     ],
     "patching_rect": [
      880,
      270,
      71,
      22
     ],
     "id": "obj-57"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "f 1.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      880,
      330,
      62,
      22
     ],
     "id": "obj-58"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "* -1.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      880,
      360,
      71,
      22
     ],
     "id": "obj-59"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "clip -4. 4.",
     "numinlets": 3,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      880,
      390,
      125,
      22
     ],
     "id": "obj-60"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Clear",
     "text": "clear",
     "texton": "clear",
     "mode": 0,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      940,
      230,
      44,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      372,
      66,
      44,
      18
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Clear",
       "parameter_shortname": "Clear",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-61"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "sel 1",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "bang",
      ""
     ],
     "patching_rect": [
      940,
      270,
      71,
      22
     ],
     "id": "obj-62"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "text": "clear",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      940,
      300,
      65,
      22
     ],
     "id": "obj-63"
    }
   },
   {
    "box": {
     "maxclass": "live.comment",
     "text": "buffer 32 s \u00b7 start/end in % del buffer \u00b7 rec 1 + preserve 0 = registra (delay lungo quanto il loop) \u00b7 freeze = suona il loop fermo \u00b7 preserve 0.5-0.9 = sovraincisione che sfuma",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1008,
      92,
      410,
      40
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      92,
      410,
      40
     ],
     "fontsize": 8.5,
     "id": "obj-64"
    }
   }
  ],
  "lines": [
   {
    "patchline": {
     "source": [
      "obj-4",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-5",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-5",
      1
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-5",
      0
     ],
     "destination": [
      "obj-7",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      0
     ],
     "destination": [
      "obj-8",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-7",
      0
     ],
     "destination": [
      "obj-6",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-8",
      0
     ],
     "destination": [
      "obj-6",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-5",
      1
     ],
     "destination": [
      "obj-9",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-3",
      0
     ],
     "destination": [
      "obj-10",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-9",
      0
     ],
     "destination": [
      "obj-6",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-10",
      0
     ],
     "destination": [
      "obj-6",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-11",
      0
     ],
     "destination": [
      "obj-7",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-12",
      0
     ],
     "destination": [
      "obj-8",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-11",
      0
     ],
     "destination": [
      "obj-9",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-12",
      0
     ],
     "destination": [
      "obj-10",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      1
     ],
     "destination": [
      "obj-13",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-13",
      0
     ],
     "destination": [
      "obj-14",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-16",
      0
     ],
     "destination": [
      "obj-24",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-24",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-24",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-19",
      0
     ],
     "destination": [
      "obj-25",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-25",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-25",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-20",
      0
     ],
     "destination": [
      "obj-26",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-26",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-26",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-21",
      0
     ],
     "destination": [
      "obj-27",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-27",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-27",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-17",
      0
     ],
     "destination": [
      "obj-28",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-28",
      0
     ],
     "destination": [
      "obj-29",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-29",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-29",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-18",
      0
     ],
     "destination": [
      "obj-30",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-30",
      0
     ],
     "destination": [
      "obj-31",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-31",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-31",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-22",
      0
     ],
     "destination": [
      "obj-32",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-32",
      0
     ],
     "destination": [
      "obj-11",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-23",
      0
     ],
     "destination": [
      "obj-33",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-33",
      0
     ],
     "destination": [
      "obj-12",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-34",
      0
     ],
     "destination": [
      "obj-36",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-36",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-36",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-35",
      0
     ],
     "destination": [
      "obj-37",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-37",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-37",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-38",
      0
     ],
     "destination": [
      "obj-40",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-40",
      0
     ],
     "destination": [
      "obj-41",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-41",
      0
     ],
     "destination": [
      "obj-42",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-42",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-42",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-39",
      0
     ],
     "destination": [
      "obj-43",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-43",
      0
     ],
     "destination": [
      "obj-44",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-44",
      0
     ],
     "destination": [
      "obj-45",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-45",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-45",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-16",
      0
     ],
     "destination": [
      "obj-48",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-46",
      0
     ],
     "destination": [
      "obj-47",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-47",
      0
     ],
     "destination": [
      "obj-48",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-48",
      0
     ],
     "destination": [
      "obj-49",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-49",
      0
     ],
     "destination": [
      "obj-50",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-50",
      0
     ],
     "destination": [
      "obj-16",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-16",
      0
     ],
     "destination": [
      "obj-53",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-51",
      0
     ],
     "destination": [
      "obj-52",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-52",
      0
     ],
     "destination": [
      "obj-53",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-53",
      0
     ],
     "destination": [
      "obj-54",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-54",
      0
     ],
     "destination": [
      "obj-55",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-55",
      0
     ],
     "destination": [
      "obj-16",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-16",
      0
     ],
     "destination": [
      "obj-58",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-56",
      0
     ],
     "destination": [
      "obj-57",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-57",
      0
     ],
     "destination": [
      "obj-58",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-58",
      0
     ],
     "destination": [
      "obj-59",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-59",
      0
     ],
     "destination": [
      "obj-60",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-60",
      0
     ],
     "destination": [
      "obj-16",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-61",
      0
     ],
     "destination": [
      "obj-62",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-62",
      0
     ],
     "destination": [
      "obj-63",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-63",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   }
  ],
  "parameters": {
   "obj-16": [
    "Rate",
    "rate",
    0
   ],
   "obj-17": [
    "Loop Start",
    "start",
    0
   ],
   "obj-18": [
    "Loop End",
    "end",
    0
   ],
   "obj-19": [
    "Record",
    "record",
    0
   ],
   "obj-20": [
    "Preserve",
    "preserve",
    0
   ],
   "obj-21": [
    "Crossfade",
    "xfade",
    0
   ],
   "obj-22": [
    "Dry",
    "dry",
    0
   ],
   "obj-23": [
    "Wet",
    "wet",
    0
   ],
   "obj-34": [
    "Loop",
    "Loop",
    0
   ],
   "obj-35": [
    "Freeze",
    "Freeze",
    0
   ],
   "obj-38": [
    "Play",
    "Play",
    0
   ],
   "obj-39": [
    "Stop",
    "Stop",
    0
   ],
   "obj-46": [
    "Half",
    "Half",
    0
   ],
   "obj-51": [
    "Double",
    "Double",
    0
   ],
   "obj-56": [
    "Reverse",
    "Reverse",
    0
   ],
   "obj-61": [
    "Clear",
    "Clear",
    0
   ],
   "parameterbanks": {},
   "inherited_shortname": 1
  },
  "dependency_cache": [],
  "latency": 0,
  "is_mpe": 0,
  "minimum_live_version": "",
  "minimum_max_version": "",
  "platform_compatibility": 0,
  "project": {
   "version": 1,
   "autoorganize": 0,
   "hideprojectwindow": 1,
   "showdependencies": 1,
   "autolocalize": 0,
   "contents": {
    "patchers": {}
   },
   "layout": {},
   "searchpath": {},
   "detailsvisible": 0,
   "amxdtype": 1633771873,
   "readonly": 0,
   "devpathtype": 0,
   "devpath": ".",
   "sortmode": 0,
   "viewmode": 0
  },
  "autosave": 0
 }
}