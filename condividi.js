// Tasto Condividi: riempie ogni <div class="cd" data-p="nome-pagina" data-t="Titolo"></div>
{
for(const c of document.querySelectorAll(".cd:empty")){c.innerHTML=`<button type="button"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 15V3M7 8l5-5 5 5M5 13v7h14v-7"/></svg>Condividi</button><span hidden></span>`;c.firstChild.setAttribute("aria-label","Condividi: "+c.dataset.t);}
document.addEventListener("click",async v=>{const c=v.target.closest(".cd");if(!c)return;const u="https://www.cronacheghiotte.it/notizie/"+c.dataset.p+".html",t=c.dataset.t+" | da Cronache ghiotte",s=c.querySelector("span");
if(v.target.closest("button[data-copia]")){const k=v.target.closest("button");try{await navigator.clipboard.writeText(t+" "+u);k.textContent="Link copiato"}catch{prompt("Copia il link:",u)}return}
if(!v.target.closest("button"))return;
if(navigator.share&&matchMedia("(pointer:coarse)").matches){try{await navigator.share({title:t,text:t,url:u});return}catch(x){if(x.name==="AbortError")return}}
if(!s.innerHTML)s.innerHTML=`<a href="https://wa.me/?text=${encodeURIComponent(t+" "+u)}" target="_blank" rel="noopener">WhatsApp</a><a href="https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(u)}" target="_blank" rel="noopener">Facebook</a><button type="button" data-copia>Copia link</button>`;
s.hidden=!s.hidden;});
}
