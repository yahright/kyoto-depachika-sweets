# 大丸・高島屋・伊勢丹の売り場以外の、京都のお店。build.py から読み込まれる。
AR=['中京・下京','祇園・清水','上京・左京','北区・西院','伏見','京都駅','京都府内']
Y,X='和菓子・せんべい','洋菓子'
Z=[]  # (分類, 店名, [地域], 場所, 公式URL, 商品)
def m(c,shop,ar,place,*it):Z.append((c,shop,ar,place,it))
def i(k,name,price,exp,img,url,note='',t=''):return dict(k=k,name=name,price=price,exp=exp,img=img,url=url,note=note,t=t)
u='https://kyoto-kuriya.jp/item/';g='https://kyoto-kuriya.jp/wp/wp-content/uploads/2022/'
m(Y,'京都くりや',['中京・下京'],'中京区大文字町（丸太町駅から徒歩約8分）。元旦・月曜休み',
 i(K,'栗おはぎ','1個 302円','当日',g+'11/kuriohagi_01.jpg',u+'87.html','丹波栗。秋〜冬だけの一番人気。年末年始は中断する年があるので電話で確認を（075-231-4564）','now'),
 i(K,'栗の園','1個 313円／4個 1,415円','7日',g+'11/kurinosono_01.jpg',u+'89.html','国産栗を丸ごと1粒包んだ焼き菓子。秋〜冬','now'),
 i(K,'一口羊羹（栗羊羹・金の実羊羹）','栗羊羹1個 238円／金の実1個 270円／8個 2,354円','14日',g+'11/hitokuchiyoukan_01.jpg',u+'91.html','秋〜冬','now'),
 i(K,'金の実（栗納豆）','袋 1,373円／6個 1,879円／10個 2,970円','夏7日・冬10日',g+'10/kinnomi_01.jpg',u+'33.html','通年。お店の代表銘菓'),
 i(K,'栗どら','1個 270円／4個 1,245円','10日',g+'10/kuridora_01.jpg',u+'50.html','通年'),
 i(K,'栗羊羹 1棹','1,620円','30日',g+'10/kuriyoukan_01.jpg',u+'54.html','通年'))
u='http://www.wakanaya.jp/item.html';b='https://baseec-img-mng.akamaized.net/images/item/origin/'
m(Y,'京都栗菓匠 若菜屋',['中京・下京'],'御池本店：中京区御池通油小路西入',
 i(K,'栗宝珠','1個 378円／2個 885円／4個 1,674円／6個 2,484円','製造から60日',b+'c51d582bd2d6e79097c1381a97517adb.jpg','https://wakanaya.base.shop/','国産栗の渋皮栗。一部の店舗のみ'),
 i(K,'栗阿彌（渋皮栗・栗納豆）','1個 270円／4個 1,242円','約60日','',u,'代表銘菓'),
 i(K,'焼き栗きんとん','1個 216円／6個 1,512円','約12日','',u),
 i(K,'栗まんじゅう','1個 162円／6個 1,188円','約20日','',u,'9月〜5月','now'),
 i(K,'京の久利（栗入り羊羹）','5個 972円／8個 1,728円','約60日','',u,'9月〜4月下旬頃','now'),
 i(K,'栗璞・抹茶栗璞（どら焼き風）','栗璞1個 216円／5個 1,263円','約14日','',u,'抹茶は9月〜5月'),
 i(K,'京栗羊羹','1個 248円／3個 907円',U,'',u),
 i(K,'しっとりほっ栗ケーキ','1個 324円','約45日','',u),
 i(K,'栗子点心','50g 500円／110g 972円','約60日','',u,'一部の店舗のみ'))
u='https://www.mizuha.co.jp/c/01/';g='https://mizuha.itembox.cloud/product/014/00000000'
w=lambda p:g+p+'/00000000'+p+'-01.jpg'
m(Y,'みずは北川（京みずは）',['京都府内'],'長岡京市。公式通販あり',
 i(K,'栗もなか 天楽 3個入（簡易袋）','1,260円','発送日を含めて16日',w('1424'),u+'tengaku/tngk3','栗の甘露煮を丸ごと1粒'),
 i(K,'栗まんじゅう 天上天鼓 4個入','3,250円','発送日を含めて7日',w('1419'),u+'tenko/402'),
 i(K,'栗ようかん 栗童子 ハーフサイズ','1,230円','発送日を含めて31日',w('1407'),u+'yokan/233'),
 i(K,'モンブラン大福 2個入','1,100円','発送日を含めて7日',w('1439'),u+'montblanc/mont2','渋皮栗が丸ごと。冷蔵'),
 i(K,'黒糖栗あん餅 8個入','870円','発送日を含めて5日',w('1443'),u+'kokutokurian/kkr8'))
u='https://housendo.shop/items/';g='https://imagedelivery.net/QondspN4HIUvB_R16-ddAQ/5f44046a7df28125bb6dbb07/';h='/fit=cover,w=460,h=460'
m(Y,'あずき処 宝泉堂',['上京・左京','京都駅'],'本店：左京区下鴨膳部町（日曜・祝日休み）。新幹線構内にも店',
 i(K,'賀茂栗','1個 330円／5個 1,840円／9個 3,130円','20日',g+'21ccde7c2794fe325020.jpeg'+h,u+'5f4419be8b4f2068584296e6','栗1粒を羊羹で包み和三盆をまぶした品。秋〜春','now'),
 i(K,'野趣栗','1,240円','14日',g+'77ab9cb5797f51d5aa35.jpeg'+h,u+'60100a8daaf04362182e38f1','国産栗の寒天寄せ 70g。期間限定','now'),
 i(K,'栗きんとん 8個入','4,100円（1個 490円）','14日',g+'dbd531679747ff7591cd.jpeg'+h,u+'5f687f0507e163296911ce8a','丹波栗。今季の通販は12月7日で終了','end'),
 i(K,'栗だより 5個入','2,000円','14日',g+'7a9fdba62be45cd52a93.jpeg'+h,u+'60100c546e84d51c20433a17','今季の通販は11月21日で終了','end'))
u='https://shop.kanshundo.co.jp/view/item/000000000';g='https://makeshop-multi-images.akamaized.net/kanshundo/'
m(Y,'甘春堂',['祇園・清水'],'東山区上堀詰町',
 i(K,'甘栗 4個入','950円（1個 250円）','製造から3週間',g+'shopimages/68/02/3_000000000268.jpg',u+'268','通年'),
 i(K,'栗ぜんざい','1,170円','製造から20日',g+'shopimages/86/02/2_000000000286.jpg',u+'286','お届けは11月20日以降','now'),
 i(K,'栗蒸し羊羹','1,620円','製造から7日',g+'shopimages/89/02/3_000000000289.jpg',u+'289','9月中旬〜11月下旬頃','end'),
 i(K,'栗餅','540円','製造から3日',g+'itemimages/000000000290_3VqTIaO.jpg',u+'290','9月上旬〜11月中旬頃','end'))
u='https://shop.kameyakiyonaga.co.jp/?pid=';g='https://img07.shop-pro.jp/PA01447/760/product/'
m(Y,'亀屋清永',['祇園・清水'],'東山区祇園石段下',
 i(K,'大人の栗羊羹','小 1,426円／中 2,160円','14日',g+'150891536.png',u+'150891536','ブランデー漬けの和栗入り。春・秋・冬','now'),
 i(K,'栗くり','5個 1,134円／10個 2,268円','20日',g+'150891577.png',u+'150891577','栗餡の桃山。通年'))
g='https://cdn.shopify.com/s/files/1/0402/5827/3444/'
m(Y,'鍵善良房',['祇園・清水'],'東山区祇園町（四条通）',
 i(K,'栗むし羊羹','半棹 2,800円／大 5,200円','発送日を含めて冷蔵5日',g+'products/th_IMG_4711.jpg','https://www.kagizen.co.jp/products/kurimushi-yokan','丹波栗。9月下旬〜11月。いまは売り切れ表示','end'))
m(Y,'幸福堂',['中京・下京'],'中京区壬生梛ノ宮町。火曜・水曜休み',
 i(K,'栗きん（栗入り金つば）','1個 200円','発送日を含めて7日','https://img10.shop-pro.jp/PA01049/078/product/151492071.jpg','https://www.koufukudo.net/?pid=151492071','8月〜2月','now'))
m(Y,'寛永堂',['中京・下京'],'四条本店（四条通）',
 i(K,'豊栗きんとん 6個入','3,850円','約90日','https://makeshop-multi-images.akamaized.net/kaneidoshop/itemimages/000000000226_5s9VhJB.png','https://shop.kaneido.com/view/item/000000000226','販売は3月31日まで。通販は売り切れ表示','now'))
m(Y,'京丹波 錦市場本店',['中京・下京'],'中京区錦小路通麩屋町東入（錦市場）',
 i(K,'焼ポン（焼き栗・冷凍）230g','1,200円',U,'https://kyotanba.co.jp/storage/products/kuri2.webp','https://kyotanba.co.jp/items','添加物なしの焼き栗。値段は公式通販のもの'))
g='https://kyo-yakiguri.com/renewal/wp/wp-content/themes/kyo-yakiguri/img/kyoto/product0';u='https://kyo-yakiguri.com/hisaya-cafe/'
m(X,'比沙家 HISAYA CAFE 京都清水坂本店',['祇園・清水'],'東山区清水2丁目',
 i(K,'丹波栗のプレミアムモンブラン','1,380円（飲み物つき 1,680円）','お店で食べる品',g+'1.jpg',u,'目の前で絞るモンブラン'),
 i(K,'焼栗ソフトクリーム（栗の実入り）','600円','お店で食べる品',g+'2.jpg',u,'清水本店限定'),
 i(K,'栗大福 ラム酒入り','450円',U,g+'7.jpg',u,'渋皮栗とホイップクリーム'),
 i(K,'焼きぐり 180g','756円（300g 1,080円）',U,g+'4.jpg',u,'砂糖・着色料なしの焼き栗'))
u='https://online.capocapo.com/?pid=';g='https://img21.shop-pro.jp/PA01494/414/product/'
m(X,"菓歩菓歩（bio sweet's capocapo）",['上京・左京','京都府内'],'京都御所西店：上京区堀松町／本店：京丹波町坂原。火曜・水曜休み',
 i(K,'新栗モンブラン 2個セット','2,800円','冷凍30日（解凍後 冷蔵2日）',g+'182818305.jpg',u+'182818305','2026年の新栗。数量限定','now'),
 i(K,'和栗の御菓子 1本','6,264円','冷凍30日（解凍後 冷蔵5日）',g+'174543123.jpg',u+'174543123','2026年の新栗','now'),
 i(K,'渋皮栗フィナンシェ 5個入','2,430円（1個 486円）','冷凍30日（解凍後 冷蔵5日）',g+'183925498.jpg',u+'183925498'),
 i(K,'渋皮栗のパウンドケーキ 1本','6,264円','冷凍30日（解凍後 冷蔵3日）',g+'174543185.jpg',u+'174543185','通販は品切れ表示'),
 i(K,'渋皮栗タルト ホール','5,832円','冷凍30日（解凍後 冷蔵2日）',g+'174619873.jpg',u+'174619873','通販は品切れ表示'),
 i(K,'渋皮栗のガトー・ショコラテリーヌ','4,000円','解凍後2日',g+'184363773.jpg',u+'184363773','通販は品切れ表示'))
u='https://www.grandmarble.com/onlineshop/?md=detail&itemid=';g='https://www.grandmarble.com/onlineshop/data/'
m(X,'グランマーブル',['祇園・清水'],'祇園本店',
 i(K,'和栗のモンブラン（マーブルデニッシュ）','2,160円','発送日より11日',g+'27/1.jpg',u+'27','通販の注文は2月28日まで','now'),
 i(K,'翠 SUI 丹波栗','7,560円','発送日より7日',g+'2089/1.jpg',u+'2089','丹波産の渋皮栗と栗ペースト'))
u='https://www.kashishokunin.co.jp/products/';g='https://www.kashishokunin.co.jp/img/'
m(X,'菓子職人',['北区・西院'],'右京区西院西高田町',
 i(K,'フレンチモンブラン','700円',U,g+'products/regular/montblanc_french.jpg',u),
 i(K,'和栗のタルト','750円',U,g+'products/regular/newslide_kuri_tart.jpg',u,'国産の渋皮つき栗'),
 i(K,'丹波栗のモンブラン ホール','4,200円',U,g+'deco/flavor/tanba_mont_blanc.jpg',u,'予約のみ'))
m(X,'パティスリーカラン',['北区・西院'],'北区西賀茂坊ノ後町',
 i(K,'モンブラン ホール','4号 2,430円／5号 3,240円／6号 4,536円',U,'https://www.patisserie-karan.jp/wp-content/uploads/2026/05/画像1.jpg','https://www.patisserie-karan.jp/','和栗ペーストと栗。店頭受け取りの予約品'))
m(Y,'九条ねぎ京えびせんべい処 本家佳長',['京都駅'],'京都駅ビル1F おみやげ小路 京小町／ポルタB1F きょうこのみ',
 i(E,'九条ねぎ京えびせんべい','8枚 1,069円／12枚 1,479円／16枚 2,073円／24枚 3,132円','90日','https://wester-mall.westjr.co.jp/on/demandware.static/-/Sites-MIRAKL/default/dw9ffa75c4/images/medium/7b2/7b263a7ec7ef4018a8f5a511656c2b1f.jpg','https://honke-yoshinaga.jp/','値段は公式の改定表（2026年2月）。期限と写真はJR西日本の通販（16枚入）'),
 i(E,'京野菜天ぷらせんべい','10枚 1,404円／16枚 2,138円',UN,'','https://honke-yoshinaga.jp/','えびせんべいに京野菜の天ぷら'))
m(Y,'京西陣菓匠 宗禅',['上京・左京','京都駅'],'西陣本店：上京区寺之内通浄福寺東角／京都駅の京小町・ポルタにも店',
 i(E,'七彩 朱珍 16袋詰','4,806円（朱珍は1,026円から）','30日以上の品を発送','https://souzen.itembox.cloud/product/004/000000000427/000000000427-01.jpg','https://souzen.co.jp/c/syutin/go_ka_78','食べられる海老せんべいの器に入ったあられ'),
 i(E,'極朱珍 8箱詰合せ','3,510円（1箱 394円から）',UN,'','https://souzen.co.jp/c/kwm_syuchin/go_ka_523','海老せんべいの器に7種のあられ'))
u='https://www.terakoyahonpo.jp/c/product/product01/';g='https://senbei.itembox.cloud/product/'
m(Y,'京都おかき処 寺子屋本舗',['伏見'],'伏見店（伏見稲荷の近く）。ほかにも店あり',
 i(E,'桜えび 48g','670円',U,g+'006/000000000696/000000000696-01.jpg',u+'ASF-005','桜えび入りの塩味せんべい'),
 i(E,'京あられ マヨネーズ 60g','626円',U,g+'007/000000000706/000000000706-01.jpg',u+'ASF-015','海老・ごま・青のり・白餅の4種'))
m(X,'パティスリー洛甘舎',['中京・下京'],'東洞院六角（烏丸御池駅の近く）',
 i(K,'洛甘バターサンド マロン','1個 324円／5個 1,620円',U,'https://rakkansha.jp/wordpress/wp-content/uploads/2026/04/洛甘バターサンド_202604.jpg','http://rakkansha.jp/sweets/honten/','渋皮栗入りのバタークリーム。通年。写真は4種'))
cats={Y:[],X:[]}
for z in Z:cats[z[0]].append(z)
body=nav='';c_=0
for c,L in cats.items():
    L.sort(key=lambda z:-sum(bool(s['img']) for s in z[4]))
    body+=f'<section class="cat"><h2>{c}</h2>';nav+=f'<div class="ng"><p>{c}</p>'
    for _,sh,ar,pl,it in L:
        c_+=1
        chips=''.join(f'<span class="chip ar">{x}</span>' for x in ar)
        cards=''.join(map(card,sorted(it,key=lambda s:(s['t']=='end',not s['img'],RK[s['t']]))))
        body+=f'<section class="shop" id="m{c_}" data-s="{" ".join(ar)}"><header><h3>{e(sh)}</h3>{chips}<span class="cnt"></span></header><p class="lead">{e(pl)}</p><ul class="grid">{cards}</ul></section>'
        nav+=f'<a href="#m{c_}">{e(sh)}<span></span></a>'
    body+='</section>';nav+='</div>'
T_='京都の街のお店 栗またはエビのお菓子';D_='デパ地下（大丸・高島屋・伊勢丹）以外の京都のお店の、写真・値段・賞味期限です。'
NG='本家尾張屋、京のあられ処 橘屋（エビは材料表まで確認できず）'
MO='京都宝製菓の栗蒸しきんつば（嵯峨）、RAUの和栗のデザート「Yama」（河原町）、永楽屋の栗入り「みかさ」、長楽館、道の駅 和、やながわの「和のモンブラン」（福知山）'
BD='船はしや（公式サイトの証明書エラー）、青木光悦堂、グラン・ヴァニーユ、アッサンブラージュ・カキモト、キニール、松屋常盤、亀末廣、大極殿本舗'
md=f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T_}</title><meta name="robots" content="noindex,nofollow"><meta name="description" content="{D_}"><meta property="og:title" content="{T_}"><meta property="og:description" content="{D_}"><meta property="og:type" content="website"><style>{CSS}@media(max-width:820px){{.bar div[data-f=s]{{flex-wrap:nowrap!important;overflow-x:auto;width:100%}}.bar button{{flex:none}}}}</style></head><body><main>{tabs(2)}<h1>{T_}</h1><p class="lead">{D_}値段は税込、2026年12月30日に公式サイトや公式通販で確認しました。通販の値段・在庫は店頭と違うことがあります。年末年始は休むお店が多いので、行く前に確認してください。</p>
<div class="bar"><div data-f="s" style="flex-wrap:wrap">{bt('','すべての地域','','true')}{''.join(bt(x,x) for x in AR)}</div><div data-f="k">{bt('','栗とエビ','','true')}{bt(K,K,'bk')}{bt(E,E,'be')}</div><label><input type="checkbox" id="h">販売期間外を隠す</label><span id="n" aria-live="polite"></span></div>
<div class="lay"><nav aria-label="お店へ移動"><details open><summary>お店を選ぶ</summary>{nav}</details></nav><div>{body}
<section class="rest"><h2>上の一覧に載せていないお店</h2><h3>商品はあるが、値段か今の販売を確認できなかった</h3><p>{MO}</p><h3>公式サイトを確認しきれなかった</h3><p>{BD}</p><h3>栗・エビのお菓子が見つからなかった</h3><p>{NG}</p></section></div></div></main><script>{JS}</script></body></html>'''
open(MP,'w').write(md)
al=[s for z in Z for s in z[4]]
print('街',len(Z),'店',len(al),'品 栗',sum(s['k']==K for s in al),'エビ',sum(s['k']==E for s in al),'写真なし',sum(not s['img'] for s in al),'期間外',sum(s['t']=='end' for s in al))
