'use strict';
// A common 56-edge host for D and any one prescribed subcubic T15.
// Host may depend on the other request. See DOUBLE15.md.
const assert = require('node:assert/strict');
const {first,pop,shape,catalogue} = require('./tail9.js');
const {keys13,decode13} = require('./tail13.js');
const bank = keys13().map(decode13);
const afterD = bank[27];
assert.deepEqual(afterD.slice(6), [1,1,3,4,11,14,16,31,39,63]);
const seen = new Set();
function check(line) {
  const [header,...words] = line.split(' ');
  const [i,x,y,...image] = [...header].map(c => parseInt(c,36));
  const afterT = bank[i];
  assert(x !== y && x < 30 && y < 30);
  assert(image.length === afterT.length && new Set(image).size === image.length);
  assert(image.every(v => v < 30));
  assert(words.length > 0 && words.length % 2 === 0);
  for (let j = 0; j < words.length; j += 2) {
    const a = parseInt(words[j],36), b = parseInt(words[j+1],36);
    for (const m of [a,b]) {
      assert(m > 0 && m < 2**30 && pop(m) === 7);
      assert(!(m & ((1<<x)|(1<<y))));
    }
    assert.equal(pop(a&b),1);
    const g = afterD.concat(Array(30-afterD.length).fill(0));
    for (const [v,m] of [[x,a],[y,b]]) {
      assert(!(g[v]&m));
      g[v] |= m;
      for (let p=m; p; p&=p-1) g[first(p)] |= 1<<v;
    }
    assert.equal(g.reduce((s,m) => s+pop(m),0),112);
    for (let u=0; u<image.length; ++u) {
      for (let p=afterT[u]; p; p&=p-1) {
        const bit = 1 << image[first(p)];
        assert(g[image[u]] & bit);
        g[image[u]] ^= bit;
      }
    }
    assert(g.every(m => pop(m) <= 3));
    assert.equal(g.reduce((s,m) => s+pop(m),0),28);
    const code = shape(g,15);
    assert(code && !seen.has(code));
    seen.add(code);
  }
}
function subcubic(code) {
  const stack = [];
  for (const c of code) {
    if (c === '(') {
      if (stack.length) ++stack[stack.length-1];
      stack.push(stack.length ? 1 : 0);
    } else if (stack.pop() > 3) return false;
  }
  return true;
}

const records = `
z454501239g876fbead a8ow bkn4
z45450123cg876fbead a8ow bkn4
z45450123cg976fbead a8hs bku8
z45450123gh986fbead a8hs bku8 lgxs ce8
z45450123ghc86fbead 4mm8 h6ps a8sg bkjk
z45450123ag786f9ebd a800 bk5c
z45450123cga86f9ebd a7b4 bku8
z45450123cg8a6f9ebd a7wg bk8w
z45450123ghca8f9ebd a7uo bkao
z45450123gh786afebd 4lts h60w a7pc bk5c
z45450123ghc86afebd 4lts h60w 4lts h64g 4lts h6bk 4n0g h6bk
z45450123cgb86a9efd a800 bk5c
z45450123cg976abefd a934 bk8w
z45450123bg876e9fad a8ow bjgg
z45450123hig6e8bfad 8hq8 zg1s jpvk o7wg
z45450123bg9768efad 4n0g h5j4
z45450123cgb768efad a7b4 bku8 a7pc bku8
z45450123ghca68efbd 4lts h60w 4lts h6bk 4lts h6ps 4n0g h6bk a7pc bku8
z45450123hig86aefbd 8tj4 cz0g k1og 1qv4
z45450123gh876dbeaf a8ow xveo
z45450132bg9768afed 4n0g h5j4
z45450132cgb768afed a7pc bku8
z45450132ghb768afed 9vgg y1j4
z45450132ag9768bfed 4n0g h6bk
z45450132gha768bfed 9w8w y1j4
z45450132gh7a68bfed 4nb4 h60w a96o bk5c
z45450132ghca68bfed 4nb4 h60w
z45450213gh786faebd a800 bkjk lg5c ce8
z45450213ghc86faebd 4lts h6ps a7pc bku8
z45450213gha76e8fbd a7b4 bkn4 lfgg chs
z45450213higa6e8fbd 8tj4 cyf4 k1og 1q9s k1z4 1pz4
z45450213gh876eafbd a7wg bkn4 lg1s chs
z45450213ghc76eafbd 4lts h6ps
z45450213hig86eafbd 8tj4 cz0g k1z4 1qkg
z45450213hig86daebf 8tj4 z9s0 k1og o1mo
z454503129g786feabd a800 bkjk
z45450312cg786feabd a800 bkjk
z45450312cg986feabd a7pc bku8
z45450312ghe76a8fbd 9vgg y0xs
z45450312gh9e6a8fbd a7pc bk8w
z45450312hig6ea8fbd 8gxs zfgg jp34 o7b4
z454503129g876aefbd 4lts h64g 4n7k h64g
z45450312cg876aefbd a7pc bk8w a7wg bkn4
z45450312gh786aefbd 4nb4 h60w
z45450312gh986aefbd 4n0g h6bk
z45451023gh6b8a9efd 4n7k h4xs
z4d4d0123gh876ebfa5 a8ow v34
z4d4d0123gh976ebfa5 a8hs va8
z4d4d0123ghc76ebfa5 a8hs va8 a8ow v34
z4d4d0123hig86ebfa5 8ubk 29gg
z4d4d0123gh7e6a9fb5 a800 ulc
z4d4d0123gh8e6a9fb5 a7wg uow
z4d4d0123ghce6a9fb5 a7wg uow a800 ulc
z4d4d0123gha86e9fb5 a7b4 va8
z4d4d0123ghca6e9fb5 a7wg uow a800 ulc
z4d4d0123hig86aefb5 8tj4 2lb4
z4d4d0123gh876eb5af a8ow v34
z4d4d0123gh976eb5af a8hs va8
z4d4d0123ghc76eb5af a8hs va8 a8ow v34
z4d4d0123hig86eb5af 8ubk 29gg
z4d4d0123gh7e6a95bf a800 ulc
z4d4d0123gh8e6a95bf a7wg uow
z4d4d0123ghce6a95bf a7wg uow a800 ulc
z4d4d0123gha86e95bf a7b4 va8
z4d4d0123gh8a6e95bf a7wg uow
z4d4d0123ghca6e95bf a7wg uow a800 ulc
z4d4d0123hig86ae5bf 8tj4 2lb4
z4d4d0125gh876abfe3 9wu8 16xs
z4d4d0125gh976abfe3 9wn4 174w
z4d4d0125ghc76abfe3 9wn4 174w 9wu8 16xs
z4d4d0132gh7a68bfe5 9wxs 16u8
z4d4d0132gh9a68bfe5 9wn4 174w
z4d4d0132ghca68bfe5 9wn4 174w 9wxs 16u8
z4d4d0132gh7a68b5ef 9wxs 16u8
z4d4d0132gh9a68b5ef 9wn4 174w
z4d4d0132ghca68b5ef 9wxs 16u8
z4d4d0152gh786aefb3 a800 16u8
z4d4d0152gh986aefb3 a7pc 174w
z4d4d0152ghc86aefb3 a7pc 174w a800 16u8
z4d4d0213hig86eafb5 8tj4 29gg
z4d4d1025gh6ba89fe3 9w8w 16cg
z4d4d1025ghcba89fe3 9w74 16e8
z4f4f0123ghb76e9da5 a7b4 bku8 lfnk chs
z4f4f0123hige68bda5 8ubk cz0g k2gw 1qv4 k2rk 1qkg
z4f4f0123hig76ebda5 8ubk cz0g k2gw 1qv4 k2o0 1qo0
z4f4f0123ghb768eda5 a7b4 bx34 lfgg oxs
z4f4f0123gh876eb5ad a8ow bkn4 lgu8 chs
z4f4f0123gh976eb5ad a8hs bku8 lgu8 chs
z4f4f0123hig86eb5ad 8ubk cz0g k2rk 1qkg
z4f4f0123gh8e6a95bd a7wg bk8w lgcg bsw
z4f4f0123ghce6a95bd a800 bk5c
z4f4f0123gha86e95bd a7b4 bku8 lfr4 ce8
z4f4f0123ghca6e95bd a800 bk5c
z4f4f0123hig86ae5bd 8tj4 dav4 k1og 22ps
z4f4f0125gh876abde3 9wu8 bwhs l4zk ocg
z4f4f0125gh976abde3 l4zk ocg
z4f4f0132ghb768ade5 9vgg bx34 l3ls oxs
z4f4f0132gha768bde5 9w8w bx34 l4e8 oxs
z4f4f0132higa68bde5 8igw dav4 jqm8 22ps jqww 22f4
z4f4f0132gh7a68b5ed 9wxs bwe8 l534 o8w
z4f4f0132gh9a68b5ed l534 o8w
z4f4f0132ghca68b5ed 9wn4 bwow
z4f4f0213hig76eadb5 8tj4 cz0g k1og 1qv4
z4f4f0312hige6a8db5 8tj4 cyf4 k1og 1q9s k1z4 1pz4
z4f4f0312gh876aedb5 a7wg bwhs lg1s ocg
z4f4f0312gh976aedb5 a7pc bwow lg1s ocg
z4f4f0312ghc76aedb5 a7pc bwow a7wg bwhs
z5e5e01239g786abfd4 4dts xco
z5e5e0132cg786abfd4 4dts xco
z5e5e03129g786abfd4 4dts xco
z5e5e0312cg786abfd4 4dts xco
z5f5f0123ghb768eda4 a0zk bx34
z5f5f0123higa68edb4 8n7k dav4
z5f5f0123gh976dbea4 a268 br5s
z5f5f0123gha86d9eb4 a0zk br5s
z5f5f0123gh8a6d9eb4 a1kw bqkg
z5f5f0123ghb86a9ed4 9vgg bwow
z5f5f0124hig86abed3 8l8g d83k
z5f5f0213hig86daeb4 jvcw 1x6o
z5f5f0312gh786deab4 a1og bqv4
z5f5f0312gh986deab4 a1ds br5s
z5f5f0312ghc86deab4 a1ds br5s
z5f5f0312gh876aedb4 a1kw bwhs
z5f5f0312gh976aedb4 a1ds bwow
z5f5f0312ghc76aedb4 a1ds bwow
z5f5f0312gh876ae4bd a1kw bwhs
z5f5f0312gh976ae4bd a1ds bwow
z5f5f0312ghc76ae4bd a1ds bwow
z5f5f1023ghcba89ed4 9w74 bvy8
zf5f50123ghb768eda4 4u4g h3y8
zf5f50123gh876dbea4 4sqo h0lc
zf5f50123gh976dbea4 4sjk h0sg 4vi8 gxts
zf5f50123hig86dbea4 90jk cssg
zf5f50123ghca6d9eb4 4ry8 h074 4s1s h03k
zf5f50123ghb86a9ed4 4lts h6bk
zf5f50123gh976abed4 4n0g h6bk
zf5f50123ghb768e4ad 4rcw h6ps 4u4g h3y8
zf5f50124hig86abed3 8ups cym8
zf5f50213hig86daeb4 92io cq0w
zf5f50312gh786deab4 4s1s h0hs 4utc gxq8
zf5f50312gh986deab4 4rr4 h0sg 4utc gxq8
zf5f50312ghc86deab4 4rr4 h0sg 4s1s h0hs
zf5f50312gh876aedb4 4ry8 h64g 4ups h3cw
zf5f50312gh976aedb4 4rr4 h6bk 4ups h3cw
zf5f50312ghc76aedb4 4rr4 h6bk 4ry8 h64g
zf5f50312gh876ae4bd 4ry8 h64g 4ups h3cw
zf5f50312gh976ae4bd 4rr4 h6bk 4ups h3cw
zf5f50312ghc76ae4bd 4rr4 h6bk 4ry8 h64g
zf5f51023gh6ba89ed4 4mm8 h5j4 4pog h2gw
zf5f51023ghcba89ed4 4mkg h5kw
zf5f51023higb8a9ed4 8uv4 cxa8
z4d40d123gh7c6befa5 4n0g 6grk
z4d40d123gh7c6be5af 4n0g 6grk
z4d40d123gh8c6be5af 4n7k 6gkg a9ds ue8
z4d40d132gh7c6bafe5 4ark 6t0g 4n0g 6grk a934 uow
z4d40d132gh8c6bafe5 4ark 6t0g 4n0g 6grk 9wu8 16xs a934 uow 9wxs 16u8 a96o ulc
z4d40d132gh7c6ba5ef 4ark 6t0g 4n0g 6grk 9wu8 16xs
z4d40d132gh8c6ba5ef 4n0g 6grk 9wu8 16xs a934 uow 9wxs 16u8
z4d40d215bg7c69afe3 4ark 6rts 4n7k 6fds
z4d40d215bg8c69afe3 4ark 6rts 9wxs 15nk
z4d40d215gh7c6bafe3 9wn4 174w 4n7k 6gkg a934 uow
z4d40d215gh8c6bafe3 4ark 6t0g 9wn4 174w
z4d41d023ghec86bfa5 9whs c1nk
z4d41d0237gbc86efa5 4mv4 6fds
z4d41d023ghec86b5af 9wsg c1cw
z4d41d0239g8ce6b5af 4am8 6rmo
z4d41d0237gbc86e5af 4log 6gkg 4mv4 6fds
z4d41d0239gbc86e5af 4log 6gkg 4n5s 6f34
z4d41d023ghbc86e5af a7k0 c1nk a7uo c1cw
z4d41d0257gac86bfe3 4am8 6rmo
z4d41d0259gac86bfe3 4mgw 6fs0 4n5s 6f34
z4d41d0329gbc86afe5 4am8 6rmo 4log 6gkg 9wsg 15gg
z4d41d032ghbc86afe5 9vb4 c2u8 9whs c1nk a7k0 c1nk l3r4 ue8 l4xs t7k
z4d41d0329g8cb6afe5 4log 6gkg 9vb4 16xs
z4d41d0329gac86bfe5 4mgw 6fs0 4n5s 6f34
z4d41d032ghac86bfe5 9w3k c21s a8cg c1nk l48w twg 9wsg c1cw
z4d41d0329g8ca6bfe5 4mgw 6fs0
z4d41d032gh8ca6bfe5 l48w twg
z4d41d0329gbc86a5ef 4am8 6rmo 4log 6gkg 9wsg 15gg a7uo ue8
z4d41d032ghbc86a5ef 9vb4 c2u8 9vb4 cdwg 9whs c1nk a7k0 c1nk l3r4 ue8 l3r4 15gg l4xs t7k
z4d41d032gh8cb6a5ef l3gg uow
z4d41d0327gac86b5ef 4am8 6rmo
z4d41d0329gac86b5ef 4mgw 6fs0 4n5s 6f34 9wsg 15gg
z4d41d032ghac86b5ef 9w3k cdwg l4jk 15gg
z4d41d0329g8ca6b5ef 4mgw 6fs0 9w3k 165c
z4f40f123gh7c6be5ad 4n0g h6bk
z4f40f132gh7c6ba5ed 4ark hikg 4n0g h6bk
z4f40f132gh8c6ba5ed 4n0g h6bk
z4f40f215bg7c69ade3 4ark hhds
z4f40f215bg8c69ade3 4ark hhds
z4f40f215gh7c6bade3 4ark hikg
z4f40f215gh8c6bade3 4ark hikg 9wn4 bwow
z4f41f023ghbc86eda5 4log h64g 4mv4 h4xs
z4f41f023ghec86b5ad 9whs xzr4
z4f41f0237gbc86e5ad 4log h64g
z4f41f023ghbc86e5ad a7k0 xzr4
z4f41f0239g8cb6e5ad 4log h64g
z4f41f032ghbc86ade5 4log h64g 4mv4 h4xs 9whs bvb4
z4f41f032gh8cb6ade5 4log h64g 9vb4 bwhs
z4f41f032gh8ca6bde5 4mgw h5c0
z4f41f0329gbc86a5ed 4log h64g
z4f41f032ghbc86a5ed 9vb4 y0xs a7k0 xzr4
z4f41f0327gac86b5ed 4am8 hh6o
z4f41f032ghac86b5ed 9w3k y05c 9w3k yc00 a8cg xzr4
z4f41f0329g8ca6b5ed 4mgw h5c0
z4f41f032gh8ca6b5ed 9w3k y05c
z4d410d23ghe786b5af 4a0w ho4g
z4d410d23cg87e6b5af 4a0w 6s80
z4d410d23gh87e6b5af 4a0w ho4g
z4d410d239gb786e5af 1tj4 98ps
z4d410d23cgb786e5af 4l34 6h5s
z4d410d23gh87a6e5bf 4log howw
z4d410d32cgb786afe5 498g 6t0g
z4d410d32cgb786a5ef 498g 6t0g
z4d410d329g87a6b5ef 4a0w 6s80
z4d410d32cg87a6b5ef 9vwg 16cg
z4d410d32gh87a6b5ef 4am8 hzz4
z4c4012c3796a8bdef5 fr4 izz
z4c4012c39a78eb6fd5 1hog pdb
z4c4012c39ga8eb6fd5 4a0w pdb
z4c4012c3897aeb6fd5 1hog pdb
z4c4012c3798aeb6fd5 1u4g pdb
z4c4012c37g8aeb6fd5 4am8 pdb
z4c4012c3798eab65fd 4mgw 6en
z4c4012c3798aeb65fd 4am8 6en
z4c4012c379ea8b65df 1hog pdb
z4c4012c379ae8b65df 1tj4 pdb
z4c4012c39ge8ab65df 4a0w pdb
z4c4012c3897eab65df 1tj4 pdb
z4c4012c3798eab65df 1u4g pdb
z4c4012c39ga8eb65df 4a0w pdb
z4c4012c3897aeb65df 1hog pdb
z4c4012c3798aeb65df 1u4g pdb
z4c4012c3798bae65df 1u4g pdb
z4c4021c37a89eb6df5 4am8 6en
z4c4021c36ga9eb8df5 4a0w 6jz
z4c4102c39ge6af8db5 4a0w 6jz
z4c4102c379a6ef8db5 1hog 6jz
z4c4102c379b6ae8df5 1sqo 6jz 1tj4 6jz
z4c4102c37986afdeb5 1tj4 izz 1u4g izz
z4c4102c37g86afdeb5 4mgw izz
z4c4102c379e6ad8fb5 1hog pin
z4c4102c37ge6ad8fb5 4a0w pin
z4c4102c379a6ed8fb5 1hog pin
z4c4102c379b6ae8fd5 1tj4 pin
z4c4102c37gb6ae8fd5 4l34 pin
z4c4102c379b6ae85fd 4l34 6jz
z4c4102c379e6ad85bf 1hog pin
z4c40123c7g6b8fade5 1hog d2n 1txc d2n
z4c40123c9g6b8fade5 1hog cq7 1hog crz 1u80 crz
z4c40123c7g6e8bafd5 1u4g 6en 1u4g 6gf 1u4g 6r3 1u4g 75b
z4c40123c9g68ebafd5 1u9s 6gf 1u9s 6jz 1u9s 6r3
z4c40123cgh68ebafd5 4ark 6gf 4ark 6jz 4ark 6r3 4ark 75b
z4c40123c9g6b8eafd5 1u4g 6en 1u4g 6gf 1u4g 6r3 1u4g 75b 1u4g izz
z4c40123c7g6b8dafe5 1u4g izz 1u4g 11yn
z4c40123c9g6b8dafe5 1u4g izz
z4c40123cgh6b8dafe5 4mv4 d2n
z4c40123cgh6a8bdfe5 4am8 cq7 4am8 crz 4am8 d2n 4am8 dgv 4am8 e9b
z4c40123c9g68abdfe5 1u9s izz 1u9s 11yn
z4c40123cgh68abdfe5 4ark crz 4ark cvj 4ark d2n 4n0g d2n
z4c40123c796b8fa5ed fr4 izz
z4c40123c9g68dba5ef 1u9s 11yn
z4c40132c7g6b8feda5 1tj4 vj 1tj4 xb 1tj4 17z 1tj4 2en 1tj4 dgv 1txc 17z
z4c40132c9g6b8feda5 1tj4 xb 1tj4 17z 1tj4 2en 1tj4 dgv 1u80 xb
z4c40132c7g6e8bfda5 1tj4 vj 1tj4 xb 1tj4 17z
z4c40132c9g6e8bfda5 1tj4 vj 1tj4 xb 1u80 xb
z4c40132c9g68ebfda5 1hog dgv 1tj4 vj 1tj4 xb 1tj4 10v 1tj4 17z
z4c40132cgh68ebfda5 4a0w vj 4a0w xb 4a0w 10v 4a0w 17z 4af4 17z
z4c40132c7g6e8bdfa5 1u4g 75b 1u4g q3z
z4c40132c9g6e8bdfa5 1u4g 75b 1u4g q3z
z4c40132cgh6e8bdfa5 4mv4 17z
z4c40132c9g68ebdfa5 1u9s 75b 1u9s q3z
z4c40132cgh68ebdfa5 4ark 75b 4ark dgv 4n0g 17z
z4c40132c7g6d8befa5 1u4g q3z
z4c40132cgh6d8befa5 4mv4 17z 4n5s xb
z4c40132c9g68dbefa5 1u9s q3z
z4c40132cgh68dbefa5 4n0g 17z
z4c40132c7g6b8defa5 1u4g 75b 1u4g q3z
z4c40132cgh6b8defa5 4mv4 17z 4n5s xb
z4c40132c9g6b8aefd5 1u4g 6gf 1u4g 6r3 1u4g 7xr
z4c40132c9g6a8befd5 1u4g 6en 1u4g 6gf 1u4g 75b
z4c40132c9g68abefd5 1u9s 6gf 1u9s 75b
z4c40132c796b8fe5ad fr4 75b
z4c40132c796e8bf5ad fr4 75b
z4c40132c7g6e8bd5af 1u4g q3z
z4c40132c9g68ebd5af 1u9s q3z
z4c40213c6ge9dbaf85 4am8 a7 4am8 bz 4am8 10v 4am8 1tb 4am8 2tdb
z4c40213c7g6edbaf85 1u4g a7 1u4g bz 1u4g mn 1u4g 10v 1u4g 1tb
z4c40213cgh6debaf85 4am8 a7 4am8 mn 4am8 10v 4ark cvj 4ark pin
z4c40213c7b69edaf85 fr4 6jz fr4 pin 1u4g a7 1u4g bz 1u4g 10v
z4c40213cbg69edaf85 1hog 6jz 1hog cvj 1hog pin 4am8 a7 4am8 bz 4am8 10v
z4c40213c7g6bedaf85 1u4g a7 1u4g bz 1u4g mn 1u4g 10v 1u9s 6jz 1u9s pin
z4c40213cgh6bedaf85 4am8 a7 4am8 bz 4am8 mn 4am8 10v 4ark cvj
z4c40213c7a69ebdf85 fr4 pin 1u4g bz
z4c40213cag69ebdf85 1hog 6jz 1hog cvj 1hog pin 4am8 bz 4am8 1tb
z4c40213c6ga9ebdf85 1hog 6jz 1hog pin 1tj4 pin 4am8 a7 4am8 2tdb
z4c40213cgh69ebdfa5 4am8 10v
z4c40213c6g89ebdfa5 1hog 75b 1hog dgv 1hog q3z 1u4g 10v 1u4g 75b 1u4g q3z
z4c40213cgh89ebdfa5 4aps xb
z4c40213c8g69ebafd5 1hog 6gf 1hog 6jz
z4c40213c6g89ebafd5 1hog 6en 1hog 6gf 1hog 6jz 1hog 75b 1u4g 6en 1u4g 6gf 1u4g 75b
z4c40213c6ge9dba58f 1hog pin
z4c40213c7g6edba58f 1u9s pin
z4c40213c7g6deba58f 1u9s pin
z4c40213c7a69ebd58f fr4 pin
z4c40213c6ga9ebd58f 1hog pin 1tj4 pin
z4c40213c6g89ebd5af 1hog q3z 1u4g q3z
z4c40213c6g89dba5ef 1u4g 11yn
z4c40312c7g6dabef85 1tj4 10v 4mgw a7 4mgw bz
z4c40312c9g6dabef85 4mgw a7
z4c40312c796adbef85 1u4g 10v
z4c40312c796badef85 fr4 6jz fr4 pin 1u4g mn 1u4g 10v 1u4g 1tb 1u4g cvj
z4c40312c9g6badef85 4mgw bz 4mgw mn
z4c40312c796dabe58f fr4 pin
z4c40312c7g6dabe58f 1tj4 pin
z4c41023c7g86efadb5 498g 1pr 498g 1tb 4af4 20f
z4c41023c79a68efdb5 1sqo 20f 1tj4 2en
z4c41023c7ga68efdb5 4l34 20f 4l34 e9b 4m9s 20f
z4c41023c9ga68efdb5 4l34 1pr 4l34 1tb 4l34 20f 4l34 e9b 4mkg 1pr
z4c41023c7986aefdb5 1sqo 1pr 1sqo 1tb 1sqo 20f 1sqo e9b
z4c41023c7g86aefdb5 4log 1pr 4log 20f 4log 2en 4log e9b 4log 2ur3
z4c41023c79b68fade5 1hog crz 1sqo e9b
z4c41023c7gb68fade5 498g d2n 4lhc d2n
z4c41023c9gb68fade5 498g crz 498g dgv 4ls0 crz
z4c41023c7g86afbde5 4am8 d2n 4am8 e9b 4am8 35tb 4mgw dgv
z4c41023c7986edafb5 fr4 7xr fr4 qwf
z4c41023c7g86edafb5 1hog 7xr 1hog e9b
z4c41023c9g86edafb5 1u4g 1tb
z4c41023c79b68dafe5 fr4 11yn
z4c41023c7gb68dafe5 1sqo e9b 1sqo izz 1sqo 11yn
z4c41023cghb68dafe5 498g crz
z4c41023c7ga68dbfe5 1hog e9b 1tj4 izz
z4c41023cgha68dbfe5 4a0w crz
z4c41023c7g86afb5ed 4mgw izz
z4c41023c79b68da5ef fr4 11yn
z4c41023c7gb68da5ef 1sqo 11yn
z4c41023c7ga68db5ef 1tj4 11yn
z4c41032c79b68feda5 1tj4 xb 1tj4 10v 1tj4 17z 1tj4 dgv
z4c41032c7gb68feda5 4l34 10v 4l34 dgv 4lhc 17z
z4c41032c9gb68feda5 4l34 xb 4l34 10v 4l34 dgv
z4c41032c79a68fedb5 1sqo 1pr 1sqo 1tb
z4c41032c7ga68fedb5 4l34 1pr 4l34 1tb
z4c41032c9ga68fedb5 4l34 1tb
z4c41032c7986afedb5 1sqo 2en 1sqo e9b 1sqo 1g6n
z4c41032c7g86afedb5 4log 2en 4log 2ur3
z4c41032c79b68defa5 fr4 75b fr4 q3z
z4c41032c7gb68defa5 1sqo q3z
z4c41032c9gb68defa5 1tj4 xb 1tj4 10v 1tj4 dgv 1u80 xb
z4c41032cghb68defa5 4l34 xb 4l34 10v 4l34 dgv 4ls0 xb
z4c41032c79a68defb5 fr4 qwf
z4c41032c7ga68defb5 1sqo 1pr 1sqo 1tb 1sqo e9b
z4c41032c9ga68defb5 1tj4 2en
z4c41032cgha68defb5 4l34 1tb 4l34 e9b
z4c41032c7986adefb5 fr4 7xr fr4 qwf
z4c41032c7g86adefb5 1sqo 2en 1sqo e9b
z4c42013c6g9ae8dfb5 498g 20f 4aps 1pr
z4c42013c7896eabfd5 1hog 6gf 1hog 6jz
z4c42013c6798eabfd5 fr4 6r3
z4c42013c6798dab5ef fr4 11yn
z4c4012359g68dbacef 1hog crz 1hog cvj 1u9s a7 1u9s hb
z4c401235796a8bdcef fr4 75b
z4c4012357g6a8bdcef 1hog dgv
z4c4012359g6a8bdcef 1hog 6en 1hog cq7 1hog 6gf 1u4g a7 4aps 6hb
z4c4012357g68abdcef 4a0w djj
z4c4012359g68abdcef 1hog crz 1tj4 dgv
z4c4012539g6a8becdf 1u4g 1esv
z4c4012537g68abecdf 4m9s j3
z4c4012539g68abecdf 1tj4 pdb 4mkg 6n
z4c4013529g6b8aecdf 1u4g pm3
z4c4021537869dbecaf fr4 ppr
z4c4021536789dbecaf 1u4g pdb
z4c4021536g89dbecaf 1u4g ppr
z4c41023579b68dacef 1hog d2n
z4c4102357gb68dacef 1sqo ppr
z4c41025379a68decbf fr4 pdb
z4c4102537ga68decbf 1tj4 pdb
z4c4102539ga68decbf 1tj4 pdb
z4c41035279a68decbf fr4 vor fr4 2giz
z4c4103527ga68decbf 1tj4 3iuj 1tj4 3v3f
z4c4103527986adecbf fr4 242z 1tj4 12qz 1u4g wff
z4c4201536g98daecbf 1u80 23vz
z4c4012357g6b8fadec 1hog d2n 1txc d2n 1u4g mn
z4c4012359g6b8fadec 1hog crz 1u4g bz 1u4g mn 1u4g 1tb
z4c4012359g6a8bfdec 1u4g a7 1u4g 10v 1u80 crz
z4c4012359g68abfdec 1u9s 6n
z4c4012357g6e8badfc 1u4g mn
z4c4012357g68ebadfc 1txc j3
z4c4012359g68ebadfc 1u80 xb 1u9s vj
z4c401235gh68ebadfc 4af4 hb 4af4 j3 4aps j3 4aps xb
z4c4012359g6b8eadfc 1u4g bz 1u4g 10v 1u4g 1tb
z4c4012357g6d8bafec 1u4g pdb 1u4g ppr 1u4g q3z
z4c4012357g6b8dafec 1u4g ppr
z4c4012359g6a8bdfec 1u4g pdb
z4c4012359g68abdfec 1u9s pin
z4c4012539g68abfedc 1tj4 2t9r
z4c4013257g6b8aedfc 1txc j3
z4c4013257g6a8bedfc 1txc 17z
z4c4013259g68abedfc 1u9s vj
z4c4021357869ebadfc fr4 6gf fr4 6jz fr4 75b fr4 7xr
z4c4021357g69ebadfc 4am8 a7 4am8 1tb
z4c4021358g69ebadfc 1hog 6en 1hog d2n 4aps 1pr
z4c4021356789ebadfc 1hog cq7
z4c4021356g89ebadfc 1hog 6en 1hog 6gf 1hog d2n 1hog 7xr 1u4g 6en 1u4g 6gf 1u4g 7xr 4am8 cq7 4am8 crz 4am8 35tb 4aps 1pr 4n5s 1pr
z4c4021357869dbafec fr4 qwf
z4c4021356g89dbafec 1u4g pdb 1u4g qwf
z4c41023579b68fadec fr4 6r3 1hog d2n 1sqo e9b
z4c4102357gb68fadec 1sqo 6jz 498g 1pr 498g cvj 4lhc d2n
z4c41023579a68fbdec 1hog d2n
z4c4102357ga68fbdec 1hog cq7 1hog 6jz 1hog 6r3 1tj4 6jz 1tj4 7xr 4a0w 17z 4a0w e9b
z4c4102357g86afbdec 4a0w 10v 4am8 mn 4am8 2tdb
z4c41023579b68dafec fr4 ppr
z4c4102537g86adfebc 4mgw 5mpb
z4c4103257gb68aedfc 4lhc 17z
z4c420135679ae8bdfc 1hog 75b
z4c4201357896eabdfc 1hog cq7
z4c4201356798eabdfc fr4 75b 1hog dgv
04d40d123gc6b8efa5 4ark 6rmo
04d40d132gc6b8afe5 a8sg tls
04d40d132gc6b8a5ef 4n0g 6fds a8sg tls
04d41d0237cb68efa5 4lhc 6gww
04d41d0327ca68b5ef 4l34 6hb4
04d41d0329ca68b5ef 4mkg 6fts
04f40f123gc6b8e5ad 4n0g h4xs
04f41f0329cb68a5ed 4l34 h6v4
04f41f0327c865baed 4log h6v4
04f41f0329c865baed 4log h6v4
04c4012c398dbf6ea5 1u9s cq7
04c4012c37b8de65af fr4 pdb
04c4012c37ba9e65df 1tj4 pdb 1u4g pdb
04c4012c39a8be65df fr4 pdb
04c4012c398abe65df fr4 pdb
04c4102c36e89fadb5 1u80 75b
04c4102c376a9dbef5 4l34 e9b
04c4102c3768edb5af 1txc qwf
04c4102c36e89da5bf 1u80 q3z
04c4102c376dbe85af 1txc pin
04c4102c3768deb5af 1txc qwf
04c4102c36d89ea5bf 1u80 q3z
04c4102c36a89eb5df 1u80 qwf
04c4102c376a9eb5df 4mgw qwf
04c4102c376ad58ebf 1u4g 124v
04c4102c376d95aebf 4mgw 12q7
04c4102c376a95bedf 4log 13in
04c4201c368ead95bf 1u80 ppr
04c4201c368dae95bf 1u80 ppr
04c40123c7e8bfad65 1txc pdb
04c40123cge8b5af6d 4m9s 6rz
04c40123cg8eb5af6d 4a0w j0v
04c40132c7b8afed65 1txc hb 1txc pdb
04c40132c9b8afed65 1hog pdb
04c40132c7e8badf65 1txc hb 1txc pdb
04c40132c98ebadf65 1hog pdb
04c40132cg8ebadf65 4af4 hb
04c40132c7d8baef65 1hog cq7 1hog pdb 1txc hb
04c40132c9d8baef65 1hog cq7 1hog pdb
04c40132cgd8baef65 4af4 hb 4aps 6n
04c40132cg8dbaef65 4af4 hb
04c40132c7b8daef65 1hog pdb 1txc hb
04c40132c9b8daef65 1hog pdb 1u80 6n
04c40132c7b8adef65 fr4 6en fr4 pdb
04c40132cgb8adef65 1hog 6en 1hog pdb
04c40132cga8bdef65 1hog 6en
04c40132c7b8a5ef6d 1hog j0v
04c40132c9b8a5ef6d 1u80 6hb
04c40132c9b8dae56f 1hog pdb
04c40213c79ebfad65 4am8 cq7
04c40213c89ebfad65 4a0w vj 4mkg 6n
04c41023c76e9fbd85 4a0w pin 4l34 1tb 4l34 pin
04c41023ca6e9fbd85 498g 1tb 498g pin 4ls0 bz
04c41023c76aefbd85 1sqo 1tb
04c41023c96aefbd85 1tj4 pin
04c41023cg6aefbd85 4l34 1tb
04c41023c6e89fbda5 1u80 q3z
04c41023c76e9fbda5 498g 2en
04c41023c86e9fbda5 4ls0 xb
04c41023cg6e9fbda5 9veo xb
04c41023c76a9fbde5 4l34 dgv 4l34 e9b
04c41023cgea9dbf85 1u80 bz
04c41023ca6e9dbf85 1sqo 6jz
04c41023c96aedbf85 fr4 pin
04c41023c76e9dbfa5 1hog 75b 1sqo 75b
04c41023c86e9dbfa5 1sqo 75b
04c41023cg6e9dbfa5 4log 10v 4aps xb 4ls0 xb
04c41023cg68edbfa5 1sqo 2en
04c41023c76e9dafb5 1tj4 2en 1u4g 1tb
04c41023c7689dbfe5 1tj4 11yn
04c41023ca689dbfe5 1sqo e9b 1sqo izz
04c41023c86a9dbfe5 1sqo izz 1u80 crz
04c41023cg6a9dbfe5 4log cvj 4ls0 crz
04c41023c76e95bf8d 4a0w vtb 4l34 83z 4l34 vtb
04c41023c76e95bfad 498g wen 4log wen
04c41023c768e5afbd 1txc x73
04c41023c76a95bfed 4l34 kjz 4l34 189b 4log kjz 4mgw j67 4mgw 189b
04c41023c86a95bfed 4l34 kjz 4l34 189b 4ls0 j2n
04c41023cg6a95bfed a75s j67 a79c j2n
04c41023c76e9da58f 1sqo pin
04c41032c76abfed85 1txc mn 1txc pin
04c41032c96abfed85 1u80 bz
04c41032cg6abfed85 4af4 mn 4aps bz
04c41032c968bfeda5 1u80 xb
04c41032cg68bfeda5 4af4 17z
04c41032c76edabf85 1hog cvj
04c41032c96edabf85 1u80 bz
04c41032c76ebadf85 1hog cvj 1hog pin
04c41032c76dbaef85 1txc mn 1txc pin
04c41032c768daefb5 1hog e9b
04c41032c968daefb5 1u80 1pr
04c41032cg68daefb5 4af4 20f 4aps 1pr
04c41032c768baefd5 1hog 6r3 1hog 7xr
04c41032c968baefd5 1hog 7xr
04c41032c96eadbf85 fr4 6jz fr4 pin
04c41032c76abdef85 fr4 6jz
04c41032c768bdefa5 fr4 75b fr4 q3z
04c41032cg68bdefa5 1u80 xb
04c41032c76ab5ef8d 1txc vtb
04c41032c96ab5ef8d 1u80 6mn
04c41032c968b5efad 1hog wen 1u80 77z
04c41032cg68b5efad 4aps 77z
04c42013c68eafbd95 4ls0 ppr
04c42013c68ea5bf9d 4ls0 8b3 4ls0 w0f
04c4102537689decaf 1sqo pdb
04c41025376a9decbf 4a0w cq7 4a0w pf3 1u4g pdb 4am8 cq7 4mgw qwf
04c41025386a9decbf 4a0w cq7 9w74 1epb
04c41025368a9decbf 4mkg bz
04c4012356b89fadec 1tj4 pf3
04c410235g6a9ebdfc a79c crz
04c41023576a9fbdec 1sqo 6gf 4l34 pf3 1u4g a7 1u4g pdb 1u4g 1kxb
04c4102357689dbfec 1tj4 pf3
04c410253a689defbc 1hog cq7
04c41025376a9defbc 1hog cq7
04c41025386a9defbc 1hog cq7
04c410325768baedfc 1txc hb 1txc 7xr 4af4 mn
0ag2013a49e8bg6fd5 po4 55b po4 9vz po4 jdb 127o 6tr 127o 55b 127o 9vz
0ag2013a49e8bg65fd 86s 2tn3 9ro 2v4f
0ag2013a49e8bg65df r1w d8v vsk d8v sqc emn 127o 9vz
0ag2013a59e8bg6df4 6pg emn 838 d8v j90 233
0eg0213e468bag9fd5 w9k xb
0eg0213e468bag95fd 7o8 2uxb
0eg0213e468bag95df t08 10v t08 6jz tqw a7
14d40d123g6ca8bef5 4log 6t5s
14d40d123g6ce8b5af 4log 6hb4
14d40d125g6ca8bfe3 4mv4 6rz4
15e501e23g7a68bfd4 4fcw 6ezc
14c4012c378bde6fa5 1hog pdb
14c4021c386bae75df 1hog pf3
14c4021c3769aegd5f 4log 2a6n
14c4102c3786edg5af 4lhc 23vz
14c4102c38b6de75af 4af4 pf3
14c4102c37b6de85af 4af4 pin
14c4102c37b6de95af 4am8 ppr
14c4102c3g8abd6e5f 1u9s 11zj
14c4201c379abe65df 4am8 pdb
14c4201c369abe85df 4aps pin
14c4201c379abe6d5f 4am8 vnz
14c40132c76bafed85 4af4 mn
14c40132c96bafed85 4aps bz
14c40132cg6bdaef85 4af4 mn
14c40132c76edabf85 1txc 6jz
14c40132c96badef85 1hog 6jz 1hog pin
14c40132cg6badef85 4af4 mn
14c40132c76eadbf85 1txc mn
14c40132c968dabfe5 fr4 izz
14c40132c76bda9fe5 fr4 izz
14c40213c769aebdf5 4am8 23vz
14c40213c869aebdf5 498g 23vz
14c40213c689aebdf5 1sqo 11yn
14c40213c769aebfd5 1u4g 1kxb
14c40213c7698dafe5 4l34 izz
14c40213c76b8dafe5 1tj4 izz
14c40312c76b8defa5 4af4 75b
14c41023c7e6bfad85 4m9s 10v
14c41023c7b6efad85 4m9s 10v
14c41023c786beadf5 1hog ppr 1hog 23vz
14c41023c986beadf5 1tj4 11yn 1tj4 23vz
14c41023c9b6edaf85 1tj4 6jz
14c41023cg86beafd5 1tj4 7xr
14c41032c7b6afed85 4af4 mn
14c41032c9a6bfed85 4aps bz
14c41032cgb6daef85 4af4 mn
14c41032c7e6ad9f85 1sqo pin
14c41032c7d6ba9fe5 fr4 11yn
14c41032c786dabfe5 fr4 11yn
14c41032c986dabfe5 fr4 11yn
14c41032cg86dabfe5 1u80 crz
14c41032cgb6da9fe5 1u80 crz
14c41032c986adbfe5 fr4 11yn
14c41032c786dab5ef fr4 11yn
14c42013c698bfade5 4mkg dgv
14c4103258d6ba9cef fr4 pf3
14c4103257a6bd9cef 1u4g 6gf
14c4103258a6bd9cef fr4 pf3
14c401325768fabdec 1txc j3
14c40132576bfa9dec fr4 7xr
14c40132586baf9dec fr4 75b
14c4021356a98fbdec 1sqo 1kxb
14c40213576b8fadec 4m9s d2n
14c402135869aebdfc 4ls0 crz
14c40213f869aebd5c 498g qxb
14c40213f689aebd5c 1sqo vpr
14c410235786beadfc 1hog 1r8v 1tj4 pf3
14c410235986beadfc 1tj4 pf3
14c41023f786bead5c 1txc 2a6n 4af4 121b
14c410325786fabdec 1sqo 20f 1sqo e9b
14c4103258b6af9dec 1u80 j3 1u80 crz
14c410325986baedfc 1hog pf3
14c410325g86baedfc 1hog 6gf
14c4103257d6ba9fec fr4 pf3
14c4103258d6ba9fec fr4 pf3 fr4 ppr
14c4103258a6bd9fec fr4 pf3 fr4 ppr
1ag210a439bde8c5gf 127o 55b
1dg012d436ae8bcfg5 s0w 17j v34 1an sdc 3j sdc pcv
1dg012d436ae8bc5gf ue8 1an 16xs psf
1dg013d246ea8b9fg5 s0w gv uow 42j v4w 9r
1dg013d246ea8b95gf v4w 9r
1dg013d256ea8b9fg4 v4w hn
1ag0132a468deb95gf 12gk 3ff
1ag0132a468debc5gf 1584 nv
1eg0123e468dabhfg5 3lug jb
1eg0123e568dabhfg4 3is8 3mv
1eg0132e568afbhdg4 300o 3zj
1eg0132e568adb9fg4 w60 3zj
1eg0312e56a8fbcdg4 a54 xb
1eg0312e56a8db9fg4 qqg 3an
25e510e239a786bfd4 1ny8 3lug
24c4012c378dfb6ea5 4n0g cq7
24c40123c968ebadf5 1sqo q3z 1sqo 23vz 1tj4 qwf
24c40123c968ebafd5 fr4 6gf fr4 75b
24c40132c968abedf5 1sqo pin
24c40132c968abefd5 fr4 6r3
24c40213c76e8bafd5 1sqo 6r3 1tj4 6r3 1tj4 1kxb
24c40213c7698dafe5 4l34 11yn
24c41023c7b6fead85 4m9s mn
24c41023c786beadf5 1hog qwf
24c41032c786baedf5 1txc pf3
24c40123f968ebad5c 1sqo 2a6n
24c40132f968abed5c 4ls0 q6n
24c4021356e98badfc 1tj4 1kxb
24c402135769dbafec 1tj4 23vz
24c40213f689ebad5c 1sqo vpr
24c410235786beadfc fr4 75b 1txc j3
24c41023f786bead5c 4af4 qhb
24c41032f786baed5c 1txc wen 4m9s q6n
24c420153698baefdc 4aps dgv
2dg012d346ae89bfg5 qu8 4t3 sdc cv3 ty8 1o7 ty8 qxj
2dg012d356ae89bfg4 ty8 1o7
35e5013e2g6b8f9ad4 4dhc 6cuw
34c40123c968afbde5 1hog 1r8v
34c40123cg68afbde5 498g d2n
34c41032c9d68aefb5 498g 1pr
34c41032c786ea9fd5 1sqo 6gf
34c41032c7b6ea9fd5 1u4g 6gf
34c41032cg86edbfa5 1tj4 dgv
34c4102539a68decbf 1hog pdb
34c4102357b68fadec 4a0w 2en
34c4103257b6ea9dfc 1u4g 6r3
3bg0132b578adg6fe4 vsh glr
4454510237c8f6bead 4mm8 h5j4
44d40d123g8c6ebfa5 4m9s 6fz4
44f40f123b7c6e9da5 4a0w hhs0
44c41032c786ed9fa5 1sqo q3z
44g41032568eab9dgf 38sg xb
45g501234768aebfgd c74 crj
45g501324e6b8a9fgd bsw 8h0b
45g50213f769e8adg4 30zk 1253
45g50231f769eabdg4 32dc 13j1
45g50231f869eabdg4 32gw qzh
4dgd103248a6eb9fg5 13ds 2ta3
4fgf0132476e8ab5gd 3e0w 2tyz
4fgf0132476bea95gd 3e80 2wij
4fgf021346a9e8b5gd lz4 c7
4fgf2031569aeb8dg4 khs 1od
4fgf20315796ebadg4 lvk 2ta5
5ac0213a46e8dbgfc5 2gl0 233
cdg0d132476a8befg5 1468 40r
cfg0f132469a8bedg5 oe8 75n
hag012a4378b6edfg5 13lg 3rj
keg0123e468abdhfg5 3lw8 7iv
`;
for (const row of records.trim().split('\n')) check(row);
assert.equal(seen.size,1132);
assert.deepEqual(seen,new Set(catalogue(15).filter(subcubic)));
console.log('PASS D paired with all 1132 subcubic order-15 trees');
