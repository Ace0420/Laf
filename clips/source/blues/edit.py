# Qwen-Image-Edit-2511 costume and angle stills for the Laf crooner blues video.
# usage: python edit.py <input.jpg> <job1,job2,...> <seed1,seed2,...>
import torch, sys, time
from PIL import Image
from diffusers import QwenImageEditPlusPipeline, PipelineQuantizationConfig
KEEP1=(" Keep his face, rosy nose, big ears, full white beard and moustache, the vintage silver microphone in his right hand,"
       " the giant red and white spotted toadstool above him, his sitting pose on the wooden stage, five fingers on each hand,"
       " and the painterly storybook illustration style exactly the same.")
KEEP2=(" Keep his midnight-blue fedora with the black band, midnight-blue velvet dinner jacket, white shirt, loosened black bow tie,"
       " his face, rosy nose, full white beard and moustache, the vintage silver microphone in his right hand, five fingers on each hand,"
       " the same colors, and the painterly storybook illustration style exactly the same. No text, letters or signs anywhere.")
J={
"front":("Replace his navy-blue gnome hat with a midnight-blue felt fedora with a black silk band, worn tilted slightly."
         " Change his clothes to a midnight-blue velvet dinner jacket, a crisp white shirt with an open collar, a loosened black bow tie,"
         " black trousers and shiny black shoes. He sings soulfully straight into the camera with his eyes open and warm, mouth open mid-note,"
         " holding the vintage silver microphone close, as if singing to a crowd in front of him."
         " Change the background to a 1950s supper club stage at night with a blue spotlight on him, soft haze, dark velvet curtains,"
         " and small round tables with candles in the shadows. No text, letters or signs anywhere."+KEEP1),

"close":"Change the camera to a close-up of his face and the vintage silver microphone, seen slightly from his left, as he sings a long soulful note with his eyes half closed, blue spotlight on his face."+KEEP2,
"side":"Change the camera to a side view of him in profile, facing right, singing into the vintage silver microphone toward the audience, blue spotlight behind him."+KEEP2,
"low":"Change the camera to a low angle from the stage floor looking up at him, with the red toadstool and the blue spotlight above, as he sings out to the crowd."+KEEP2,
"wide":"Change the camera to a wide shot from the back of the candlelit supper club, with dark silhouettes of the audience at small round tables in front, and him small on the stage under the red toadstool in a blue spotlight, singing."+KEEP2,
}
J["front2"]="Keep the giant red and white spotted toadstool above him, filling the top of the picture, as in the original. "+J["front"]
pq=PipelineQuantizationConfig(quant_backend="bitsandbytes_4bit",quant_kwargs={"load_in_4bit":True,"bnb_4bit_quant_type":"nf4","bnb_4bit_compute_dtype":torch.bfloat16},components_to_quantize=["transformer"])
t=time.time()
p=QwenImageEditPlusPipeline.from_pretrained("Qwen/Qwen-Image-Edit-2511",torch_dtype=torch.bfloat16,quantization_config=pq).to("cuda")
print("loaded",round(time.time()-t),flush=True)
img=Image.open(sys.argv[1]).convert("RGB")
for n in sys.argv[2].split(","):
  for s in [int(x) for x in sys.argv[3].split(",")]:
    t=time.time()
    o=p(image=[img],prompt=J[n],negative_prompt="text, letters, extra fingers, extra hands, human hands of another person, missing microphone, blurry",
        true_cfg_scale=4.0,guidance_scale=1.0,num_inference_steps=30,height=1024,width=1024,
        generator=torch.Generator("cuda").manual_seed(s)).images[0]
    o.save(f"/workspace/out/{n}-{s}.jpg",quality=90)
    print(n,s,round(time.time()-t),flush=True)
print("EDITDONE",flush=True)
