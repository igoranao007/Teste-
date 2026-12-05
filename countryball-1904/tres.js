// Camada 3D (three.js r147): renderiza bola, coroa e navios num WebGL fora da tela e devolve o canvas
// pra ser desenhado no canvas 2D (mapa, olhos, falas e efeitos continuam 2D, no estilo countryball).
// Modelos: material/3d/coroa.glb (Tianmaru, CC-BY 4.0, OpenGameArt) e encouracado/torpedeiro.glb (tools/navios.py).
(function () {
  const T = THREE;
  const R3 = { pronto: null };
  window.R3 = R3;

  let UNICO = null;
  function renderer(w, h) {
    if (UNICO) return UNICO;
    const r = UNICO = new T.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true });
    r.setPixelRatio(1); r.setSize(1024, 1024, false); r.autoClear = false; r.setScissorTest(true); r.setClearColor(0x000000, 0);
    r.outputEncoding = T.sRGBEncoding; r.toneMapping = T.NoToneMapping;
    r.localClippingEnabled = true;
    return r;
  }
  function luzes(cena, forte = 1) {
    cena.add(new T.HemisphereLight(0xf4f8ff, 0x2f5a35, .45 * forte));
    const k = new T.DirectionalLight(0xfff4e0, 1.5 * forte); k.position.set(-2.2, 3, 3.2); cena.add(k);
    const rim = new T.DirectionalLight(0xbfe6ff, .7 * forte); rim.position.set(2.5, 1.2, -2.5); cena.add(rim);
    return k;
  }
  function texturaCanvas(desenha, w = 1024, h = 1024) {
    const c = document.createElement('canvas'); c.width = w; c.height = h; desenha(c.getContext('2d'), w, h);
    const t = new T.CanvasTexture(c); t.encoding = T.sRGBEncoding; t.anisotropy = 4; return t;
  }

  // ---------- bolas ----------
  const RB = 1024, FR = 1.28;     // a esfera de raio 1 ocupa RB/(2·FR) px de raio
  let rBola, cenaBola, camBola, esfera, matBola = {};
  function esferaPlanar() {
    const geo = new T.SphereGeometry(1, 96, 64);
    const p = geo.attributes.position, uv = geo.attributes.uv;
    for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) * .5 + .5, p.getY(i) * .5 + .5);   // bandeira projetada de frente
    return geo;
  }

  // ---------- coroa e navios ----------
  const RC = 512, RN = [640, 400];
  let rCoroa, cenaCoroa, camCoroa, coroa;
  let rNavio, cenaNavio, camNavio, modelos = {}, bandeiraNavio = {};

  const saida = document.createElement('canvas');
  function pinta(cena, cam, w, h) {   // renderiza no canto do canvas WebGL e copia pra um canvas 2D próprio
    const r = UNICO; r.setViewport(0, 0, w, h); r.setScissor(0, 0, w, h); r.clear(true, true, true); r.render(cena, cam);
    if (saida.width !== w || saida.height !== h) { saida.width = w; saida.height = h; }
    const c = saida.getContext('2d'); c.clearRect(0, 0, w, h); c.drawImage(r.domElement, 0, 1024 - h, w, h, 0, 0, w, h);
    return saida;
  }
  R3.iniciar = async function (IMG) {
    // bola
    rBola = renderer(RB, RB); cenaBola = new T.Scene(); luzes(cenaBola);
    camBola = new T.OrthographicCamera(-FR, FR, FR, -FR, .1, 20); camBola.position.set(0, 0, 6);
    esfera = new T.Mesh(esferaPlanar()); cenaBola.add(esfera);
    const flagRU = texturaCanvas((g, w, h) => g.drawImage(IMG.ru, 0, 0, w, h));
    const flagJP = texturaCanvas((g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); g.drawImage(IMG.jp, -.16 * w, 0, 1.5 * w, h); });
    cenaBola.environment = new T.PMREMGenerator(rBola).fromScene(new T.RoomEnvironment(), .04).texture;
    for (const [k, map] of [['ru', flagRU], ['jp', flagJP]])
      matBola[k] = new T.MeshPhysicalMaterial({ map, roughness: .5, clearcoat: .5, clearcoatRoughness: .3, envMapIntensity: .25 });

    const loader = new T.GLTFLoader();
    const carrega = url => new Promise((ok, erro) => loader.load(url, g => ok(g.scene), undefined, erro));

    // coroa
    rCoroa = renderer(RC, RC); cenaCoroa = new T.Scene(); luzes(cenaCoroa, 1.15);
    camCoroa = new T.OrthographicCamera(-.4, .4, .4, -.4, .01, 10); camCoroa.position.set(0, .7, 2); camCoroa.lookAt(0, .15, 0);
    coroa = await carrega('material/3d/coroa.glb');
    coroa.traverse(o => { if (o.isMesh && o.material.metalness > .5) { o.material.roughness = .28; o.material.envMapIntensity = 1; } });
    // sem mapa de ambiente o ouro metálico fica preto: RoomEnvironment dá o reflexo de estúdio
    cenaCoroa.environment = new T.PMREMGenerator(rCoroa).fromScene(new T.RoomEnvironment(), .04).texture;
    cenaCoroa.add(coroa);

    // navios
    rNavio = renderer(RN[0], RN[1]); cenaNavio = new T.Scene(); luzes(cenaNavio, 1.1);
    cenaNavio.environment = new T.PMREMGenerator(rNavio).fromScene(new T.RoomEnvironment(), .04).texture;
    camNavio = new T.OrthographicCamera(-3.2, 3.2, 2, -2, .1, 40);
    camNavio.position.set(0, 7, 9); camNavio.lookAt(0, .35, 0);
    const bJP = texturaCanvas((g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); g.drawImage(IMG.jp, 0, 0, w, h); }, 192, 128);
    const bRU = texturaCanvas((g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); g.strokeStyle = '#1f4fa8'; g.lineWidth = h * .2; g.beginPath(); g.moveTo(0, 0); g.lineTo(w, h); g.moveTo(w, 0); g.lineTo(0, h); g.stroke(); }, 192, 128);
    bandeiraNavio = { jp: bJP, ru: bRU };
    const agua = new T.Plane(new T.Vector3(0, 1, 0), .02);
    for (const nome of ['encouracado', 'torpedeiro']) {
      const base = await carrega(`material/3d/${nome}.glb`);
      modelos[nome] = {};
      // pinturas de 1904: Japão cinza-escuro; Rússia em Porto Artur cinza-oliva; Frota do Báltico casco preto e chaminés amarelas
      const PINT = {
        jp: { casco: 0x2c3134, super: 0x6a7176, chamine: 0x5e6569, topo: 0x111111 },
        ru: { casco: 0x3b3f2e, super: 0x7b8065, chamine: 0x6d7258, topo: 0x111111 },
        bal: { casco: 0x121212, super: 0xd9d5c7, chamine: 0xd7a933, topo: 0x111111 },
      };
      for (const [mar, cores] of Object.entries(PINT)) {
        const m = base.clone(true);
        m.traverse(o => {
          if (!o.isMesh) return;
          const mats = Array.isArray(o.material) ? o.material : [o.material];
          const novos = mats.map(mt => { const c = mt.clone(); const k = mt.name.replace(/\.\d+$/, ''); if (cores[k]) c.color.setHex(cores[k]).convertSRGBToLinear(); c.clippingPlanes = [agua]; return c; });
          o.material = Array.isArray(o.material) ? novos : novos[0];
        });
        // bandeira de popa no mastro de ré
        const torp = nome === 'torpedeiro';
        const fl = new T.Mesh(new T.PlaneGeometry(torp ? .36 : .5, torp ? .24 : .33), new T.MeshBasicMaterial({ map: mar === 'jp' ? bJP : bRU, side: T.DoubleSide, clippingPlanes: [agua] }));
        fl.position.set(torp ? .22 : -1.2, torp ? .9 : 1.82, 0);
        m.add(fl); m.userData.flag = fl;
        modelos[nome][mar] = m;
      }
    }
  };

  // ----- API usada pelo index.html -----
  // bola: devolve canvas RB×RB com a esfera de raio RB/(2·FR) px no centro
  R3.bola = function (flag, o = {}) {
    esfera.material = matBola[flag];
    const m = esfera.material, rv = o.raiva || 0;
    m.color.setRGB(1, 1 - .78 * rv, 1 - .85 * rv);
    m.emissive.setRGB(.35 * rv, 0, 0);
    esfera.rotation.set((o.pitch || 0), (o.yaw || 0), 0);
    return pinta(cenaBola, camBola, RB, RB);
  };
  R3.escalaBola = FR;
  // coroa: canvas RC×RC; a base da coroa fica no pixel (RC/2, ancoraY)
  R3.coroa = function (giro = 0) {
    coroa.rotation.set(0, giro, 0);
    return pinta(cenaCoroa, camCoroa, RC, RC);
  };
  R3.coroaAncora = [.5, .69]; R3.coroaLarg = .62;   // fração do canvas
  // navio: canvas RN; rumo = ângulo da proa na tela (rad, 0 = direita, sentido horário pra baixo)
  R3.navio = function (tipo, mar, rumo = 0, o = {}) {
    cenaNavio.remove(...cenaNavio.children.filter(c => c.userData.navio));
    const m = modelos[tipo][mar]; m.userData.navio = true; cenaNavio.add(m);
    m.rotation.set(0, 0, 0); m.rotation.y = Math.atan2(-Math.sin(rumo), Math.cos(rumo));
    m.rotateX(o.adernar || 0);                       // aderna (balança/tomba de lado)
    m.position.y = -(o.afunda || 0) * 1.2;
    m.userData.flag.rotation.y = Math.sin((o.t || 0) * 6) * .25;
    return pinta(cenaNavio, camNavio, RN[0], RN[1]);
  };
  R3.navioPx = RN; R3.navioUnid = 6.4;   // largura do quadro em unidades do modelo
})();
