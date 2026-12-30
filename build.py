import json,html,sys
D,T,I='大丸','高島屋','伊勢丹'
B='https://www.bankaku.co.jp/';O='https://www.ogurasansou.co.jp/';TK='https://www.takashimaya.co.jp/';TS='https://shop.tsuruyayoshinobu.jp/'
tk=lambda c:(TK+'sto/image/product/product_image_main/%s/%s-001.jpg'%(c[-4:],c),TK+'shopping/product.html?p_cd=%s&sub_cd=001'%c)
bk=lambda c:(B+'img/goods/L/%s.jpg'%c,B+'shop/g/g%s/'%c)
S=[];U='公式に記載なし'
def a(k,shop,st,name,price,exp,img,url,note=''):S.append(dict(k=k,shop=shop,st=st,name=name,price=price,exp=exp,img=img,url=url,note=note))
K,E='栗','エビ'
a(E,'坂角総本舖',[D,I],'ゆかり 8枚入','691円','製造日より60日',*bk('00006213'))
a(E,'坂角総本舖',[D,I],'姫ゆかり 16枚入','864円','製造日より60日',*bk('00308010'))
a(E,'坂角総本舖',[D,I],'さくさく日記［海老］6袋入','648円','製造日より60日',*bk('02006016'))
a(E,'坂角総本舖',[D,I],'ゆかり菓撰 きそひ 16枚＋6袋入','2,160円','製造日より60日',*bk('06020020'))
a(E,'桂新堂',[T],'海老づくし','2,700円','製造日より31日以上',*tk('0002517377'),'車えび・甘えび・赤えびの詰合せ')
a(E,'桂新堂',[T],'海老づくし','3,240円','製造日より31日以上',*tk('0002517378'),'詰合せ。4,320円・5,400円もあり')
a(E,'小倉山荘',[T,I],'定家の月えび ご愛食用袋 19袋','832円','製造日より90日',O+'img/goods/L/00359_29cd8ad3c3674a299843a48a2e61f150.jpg',O+'shop/g/g00359/')
a(E,'小倉山荘',[T,I],'美味一趣 えびあられ 100g','519円','製造日より90日',O+'img/goods/L/53789_3f74a4f9f81a4dbaa07d92966f280313.jpg',O+'shop/g/g53789','公式通販は在庫切れ')
a(E,'赤坂柿山',[I],'プチハート えびしお 14g','152円',U,'https://www.kakiyama.com/img/items/A00100_mizuho_001_heartebishio_02.jpg','https://www.kakiyama.com/items/item42.html','店頭販売のみ')
H='https://www.hayashi-mansyodo.jp/item/'
a(K,'林万昌堂',[D,I],'袋入り甘栗 200g','880円','焼きたて3日／真空パック20日',H+'images/05_top_img.jpg',H+'fukuro.html')
a(K,'林万昌堂',[D,I],'木箱入り甘栗 小々 470g','2,750円','真空なし5日／真空パック20日',H+'images/01_top_img.jpg',H+'kibako.html')
a(K,'林万昌堂',[D,I],'甘栗納糖 1袋 50g','350円','製造日より90日',H+'images/04_top_img.jpg',H+'natto.html')
A='https://www.otoemon.com/shop/'
a(K,'足立音衛門',[D],'栗のテリーヌ 1本','5,670円','冷蔵で約30日',A+'images/detailed/31/k0003-b101tl.jpg',A+'fytj-k0003/','通販の送料込み価格。店頭価格は異なる可能性')
a(K,'足立音衛門',[D],'冬の栗のケーキ 1本','2,880円','常温で約30日',A+'images/detailed/31/k0164-b101tl.jpg',A+'fytj-k0164/','2月28日までの季節限定。通販価格')
M='https://www.kyoto-quality.com/'
a(K,'マールブランシュ',[D],'モンブラン','公式に記載なし',U,M+'img/item/000700363/000700363_1.jpg',M+'i/000700363','大丸京都店での販売を公式に明記。12/29〜1/3は休止の場合あり')
a(K,'マールブランシュ',[D],'福ひつじ・モンブラン','公式に記載なし',U,M+'img/item/000700626_store/000700626_920_760.jpg',M+'i/000700626_store','大丸京都店での販売を公式に明記。1月3日まで')
a(K,'マールブランシュ',[D],'ムッシュ・モンブラン','公式に記載なし',U,M+'img/item/000720123/000720123.jpg',M+'i/000720123','大丸京都店での販売を公式に明記。12/29〜1/3は休止の場合あり')
W='https://www.sentaro.co.jp/'
a(K,'仙太郎',[D,T,I],'栗むし（中）1本','1,080円',U,W+'images/kuri_cyu01.jpg',W+'wagashi/kuri_mushi_m.html','1月3日頃まで。一部店舗を除く')
a(K,'仙太郎',[D,T,I],'渋栗むし 1個','486円',U,W+'images/shibukuri_mushi01.jpg',W+'wagashi/shibukuri_mushi.html','12月30日まで。一部店舗を除く')
a(K,'仙太郎',[D,T,I],'ふっ栗 1個','378円',U,W+'images/fukkuri1.jpg',W+'wagashi/fukkuri.html','1月5日頃まで。一部店舗を除く')
a(K,'老松',[D,I],'栗まんじゅう','1,458円〜4,212円','製造日から45日','https://img09.shop-pro.jp/PA01042/321/product/100285313.jpg','https://oimatu.co.jp/?pid=100285313')
a(K,'老松',[D,I],'秋の栗菓子詰合せ（丹波太郎・栗まんじゅう）','5,022円','丹波太郎80日／栗まんじゅう45日','https://img09.shop-pro.jp/PA01042/321/product/109261737.jpg','https://oimatu.co.jp/?pid=109261737','丹波太郎は栗羊羹')
a(K,'笹屋伊織',[D,T,I],'栗パイ・すいーとぽてと詰合せ 4個入','1,512円','製造より40日','https://www.sasayaiori.com/wp-content/uploads/2026/10/b339251b5a9e26643f050ec191679780.png','https://www.sasayaiori.com/shop/products/p-20742/','秋〜冬の販売')
a(K,'鶴屋吉信',[D,T,I],'京観世 栗 4個入','1,890円','11〜12月は30日',TS+'cdn/shop/files/4___10_1200x1200.jpg',TS+'products/20210028','店頭販売は12月下旬まで')
a(K,'鶴屋吉信',[D,T,I],'栗羊羹','2,484円','1年',TS+'cdn/shop/products/1_072284b6-9dc1-4c74-b25f-0b2cb3366ea4_1200x1200.jpg',TS+'products/32600001','公式通販は販売期間外')
a(K,'鶴屋吉信',[D,T,I],'つばらつばら 栗 1個','346円','製造日から7日',TS+'cdn/shop/files/2024_PK__1_5a611344-4ed9-40d0-8539-adf99420c2bd_1200x1200.jpg',TS+'products/11200001','店頭販売は9月初旬〜11月下旬（今は期間外）')
G='https://www.kitchoan.jp/'
a(K,'宗家 源吉兆庵',[D],'御前栗 6個入','2,916円','発送から20日',G+'img/goods/L/k0103.jpg',G+'shop/g/gk0103/','1月上旬まで')
a(K,'宗家 源吉兆庵',[D],'栗あずき詰合せ 6個入','2,312円','発送から40日',G+'img/goods/L/k0914.jpg',G+'shop/g/gk0914/','1月上旬まで')
a(K,'菓匠 清閑院',[D],'栗しぐれ 12個入','3,456円','製造日より31日以上',*tk('0002522067'),'価格と期限は高島屋オンラインの表示')
P='https://www.hontaka.jp/'
a(K,'本髙砂屋',[D],'栗万十 1個','216円',U,P+'wp-content/uploads/2023/10/23kuriman_img_600px.jpg',P+'commodity/japanese/2023kuriman/')
a(K,'本髙砂屋',[D],'栗椿 1個','270円',U,P+'wp-content/uploads/2023/10/23kuritubaki_img_600px-e1698979903569.jpg',P+'commodity/japanese/2023kuritubaki/')
a(K,'ゴンチャロフ',[D],'マロングラッセ 6個入','1,620円',U,'https://www.goncharoff.co.jp/wp/wp-content/uploads/2026/08/mv01_marrons.png','https://www.goncharoff.co.jp/item/marronsglaces/','お酒使用。70g入は702円')
N='https://taneya.jp/'
a(K,'たねや',[T],'栗月下 1個','1,512円','20日',N+'upload/okashi/img/kurigekka@2x.jpg',N+'okashi/season/kurigekka','1月中旬まで')
a(K,'たねや',[T],'栗の子 2個入','994円','15日',N+'upload/okashi/img/kurinoko@2x.jpg',N+'okashi/season/kurinoko','1月中旬まで')
a(K,'たねや',[T],'栗饅頭 10個入','2,916円','出荷から7日（10〜5月）','https://shop.taneya.co.jp/on/demandware.static/-/Sites-masterCatalog/default/dwe886c30c/product/70964/70964_main.png','https://shop.taneya.co.jp/taneya/tc005/70964.html')
a(K,'叶 匠壽庵',[T],'栗山家 10個入','3,132円','製造日より30日',*tk('0002371662'))
a(K,'叶 匠壽庵',[T],'季寄せ（栗）','4,168円','製造日より16日',*tk('0002502754'),'あも（栗）・栗山家・一壺天の詰合せ')
Q='https://boulmich.shop/view/item/'
a(K,'ブールミッシュ',[T],'ガトー・オ・マロン 1個','378円','約60日前後','https://makeshop-multi-images.akamaized.net/boulmichshop/shopimages/33/03/9_000000000333.jpg',Q+'000000000333','4個入は1,512円')
a(K,'小倉山荘',[T,I],'栗羊羹 きんとん仕立て 3個箱','2,106円','90日',O+'img/goods/L/83763_102db16cc3c5452eb9232ee438b8d161.jpg',O+'shop/g/g83763/')
a(K,'小倉山荘',[T,I],'栗まんじゅう 10個箱','2,916円','20日',O+'img/goods/L/83240_25a993633e79479fb92e910e92fed0c4.jpg',O+'shop/g/g83240/','公式通販は在庫切れ')
R='https://wagurisenmon-saori.com/'
a(K,'和栗専門 紗織',[I],'錦糸モンブラン「紗」','公式に記載なし','店内飲食',R+'img/resize/sec2-img1.jpg',R,'伊勢丹店のメニュー・価格は未確認')
UN='今回は未確認'
def n(k,shop,st,name,price,exp,img,url,note='',t=''):
    a(k,shop,st,name,price,exp,img,url,note);S[-1]['t']=t
def base(b):return lambda p:b+p
SHOPIFY='https://cdn.shopify.com/s/files/1/'
# --- 既存データの更新
def upd(shop,name,**kw):
    r=[s for s in S if s['shop']==shop and s['name'].startswith(name)];assert len(r)==1,(shop,name,len(r));r[0].update(kw)
for nm,pr in (('モンブラン','648円'),('福ひつじ・モンブラン','756円'),('ムッシュ・モンブラン','1,944円')):upd('マールブランシュ',nm,price=pr,st=[D,T,I])
for nm in('モンブラン','福ひつじ','ムッシュ'):
    s=[s for s in S if s['shop']=='マールブランシュ' and s['name'].startswith(nm)][0];s['t']='now' if nm=='福ひつじ' else ''
    s['note']='大丸京都店での販売を公式に明記。'+('1月3日まで。' if nm=='福ひつじ' else '')+'高島屋・伊勢丹での取り扱いは未確認'
upd('本髙砂屋','栗万十',exp='10日');upd('本髙砂屋','栗椿',exp='10日')
for sh,ns in {'仙太郎':['栗むし','渋栗むし','ふっ栗'],'宗家 源吉兆庵':['御前栗','栗あずき'],'たねや':['栗月下','栗の子'],'足立音衛門':['冬の栗'],'笹屋伊織':['栗パイ・すいーと']}.items():
    for x in ns:upd(sh,x,t='now')
upd('鶴屋吉信','つばらつばら',t='end',note='店頭販売は9月初旬〜11月下旬')
# --- 追加
m=base('https://www.kyoto-quality.com/')
n(K,'マールブランシュ',[D,T,I],'モンブランロワイヤル 直径12cm','3,996円',U,m('img/item/000730117/000730117.jpg'),m('i/000730117'),'取り扱い店は未確認')
g=base('https://ninigi.co.jp/wp/wp-content/uploads/');gu=lambda i:'https://ninigi.co.jp/item/%d.html'%i
for nm,p,i,im,no,t in [('抹茶クリームと渋皮栗の福','496円',130,'2024/03/抹茶くり1950-1350-1024x709.jpg','通年',''),('大人のくりの福','496円',129,'2024/07/大人1950-1350-1024x709.jpg','通年',''),('栗乃宝珠','388円',471,'2024/10/極み栗-1024x681.jpg','季節限定。販売時期は店に確認',''),('美ッくり','313円',122,'2024/02/山ハ祭-1024x681.jpg','9〜12月頃','now'),('王様くりの福','507円',131,'2024/07/王様くり（粒あん）1950-1350-1024x709.jpg','9〜11月','end'),('渋皮栗パイ','280円',116,'2024/03/渋皮くりのパイ1080×772-1024x732.jpg','9〜11月頃','end')]:
    n(K,'祇をん ににぎ',[D,I],nm,p,U,g(im),gu(i),no,t)
g=base('https://www.a-n.kyoto.jp/')
n(K,'京都祇園あのん',[D,I],'あんぷりん（栗）4個入','2,354円','2027年3月7日（通販の表示）',g('html/upload/save_image/1023144351_653608174f1e1.jpg'),g('products/detail/26'))
n(K,'京都祇園あのん',[D,I],'あんぽーね（栗きなこ）','1,998円〜',U,g('html/upload/save_image/1023124247_68f9a43783509.jpg'),g('products/detail/22'),'公式通販は売り切れ')
for k,nm,p,x,i in [(K,'栗しぼり','291円','120日',190446420),(K,'ミニ栗まん','432円','45日',169471711),(K,'栗子焼','486円','30日',169471734),(K,'栗きんつば','594円','2027年2月7日以降',187853753),(E,'磯えび','518円','120日',169928481)]:
    n(k,'伊藤軒',[T,I],nm,p,x,'https://img21.shop-pro.jp/PA01483/017/product/%d.jpg'%i,'https://kyoto-itoken.shop-pro.jp/?pid=%d'%i)
g=base('https://baseec-img-mng.akamaized.net/images/item/origin/');u=base('https://ecstore.bunnosuke.jp/items/')
n(K,'文の助茶屋',[I],'栗ぜんざい','702円','製造日から3日',g('77e80418817bbd455ae67383540fdf2a.jpg'),u('38472237'),'公式通販は売り切れ')
n(K,'文の助茶屋',[I],'おうち甘味 栗ぜんざい','648円','180日',g('10a0d16245810c0f91c37b26acd34147.jpg'),u('78662340'))
n(E,'京月待庵',[D],'ふんわりえびせん 50g','450円','製造から60日','https://makeshop-multi-images.akamaized.net/tsukimachian/itemimages/000000000025_PCtsONj.jpg','https://kyo-tsukimachian.shop/view/item/000000000025')
n(K,'菓子ワビヤ',[T],'料理長の帽子 丹波栗','1個 454円／5個箱 2,484円',U,'https://www.wabiya.com/app/uploads/2026/10/261009_news01.jpg','https://www.wabiya.com/news/post-741/','秋限定。今の販売は店に確認')
g=base('http://www.kyogashi.info/')
n(K,'二條若狭屋',[I],'ふく栗・やき栗 詰合せ 4個入','1,684円','常温で10日','https://baseec-img-mng.akamaized.net/images/item/origin/2974bc86d9a774ddd020b452feaa2657.jpg','https://wakasaya.theshop.jp/categories/2343670','通年。単品はやき栗410円、ふく栗432円')
g=base('https://www.toraya-group.co.jp/products/');h=base(SHOPIFY+'0641/4503/1410/files/')
for nm,p,x,im,s_,no in [('小形羊羹 新栗','389円','製造から6か月','7926193520882_og.jpg','yokan-petite-shinguri','10/1〜11月中旬'),('栗ごよみ','346円','製造から50日','7926245261554_og.jpg','nerigashi-kurigoyomi','9/23〜11月中旬'),('栗蒸羊羹（中形）','2,700円','製造から24日','7926243393778_og.jpg','seasonal_yokan-kurimushiyokan_medium','9/23〜11月中旬'),('栗蒸羊羹（竹皮包）','5,400円','製造から24日','7926243459314_og.jpg','seasonal_yokan-kurimushiyokan','9/23〜11月中旬')]:
    n(K,'とらや',[D,T,I],nm,p,x,h(im),g(s_),'販売は'+no,'end')
g=base('https://www.sasayaiori.com/wp-content/uploads/');u=lambda i:'https://www.sasayaiori.com/shop/products/p-%d/'%i
n(K,'笹屋伊織',[D,T,I],'KURIプリン','432円','製造より90日',g('2018/10/be53ea581130b87ef1c039cd4fee2d0b-e1798077939801.jpg'),u(476),'冬の商品。店舗限定','now')
n(K,'笹屋伊織',[D,T,I],'栗パイ 1個','324円','製造より40日',g('2018/10/20180910_267-1920x1280.jpg'),u(1685),'秋〜冬','now')
n(K,'笹屋伊織',[D,T,I],'栗蒸羊羹','2,160円',U,g('2018/10/20180910_293.jpg'),u(559),'店舗限定')
n(K,'笹屋伊織',[D,T,I],'千客万来','2,484円','製造日より31日以上',*tk('0000005162'),'刻み栗入りの白あん')
g=base('https://kyotoselection.jp/products/');h=base(SHOPIFY+'0833/6549/5002/files/');kn='京都セレクション（通販）の表示'
n(K,'長久堂',[I],'子持栗（箱入り）','2,260円','製造日より3日',h('12151550_548e84c8e6275.jpg'),g('子持栗箱入り-長久堂'),kn)
n(K,'長久堂',[I],'栗蒸羊羹 山の幸','2,700円','15日',h('4f1bdf661c324645641da8b3803be40d.jpg'),g('栗蒸羊羹-山の幸-長久堂'),kn)
n(K,'千本玉寿軒',[I],'栗羊羹','1,296円','30日',h('f97ed2dbbc0e7c1aece94f11c1e96fd3.jpg'),g('senbontamajuken-2270'),kn)
n(K,'ぼうだい',[I],'京の甘なっと詰合せ（小豆・栗）','1,080円','20日',h('image_cd7cd1ce-5fa8-4e99-be1f-793252bac760.png'),g('京の甘なっと詰合せ小豆-栗-ぼうだい本舗'),kn)
g=base('https://kashin-ohsuga.com/products/');h=base(SHOPIFY+'0901/6252/8575/files/')
n(K,'菓心おおすが',[I],'栗の実パイ 1個','400円','約20日',h('kurinomipai_002_s.jpg'),g('item0124'),'6個入は2,750円')
n(K,'菓心おおすが',[I],'三十五万石 一粒国産栗入 1個','350円','約6日',h('sanjugomangoku_kuri_001.jpg'),g('item0009'),'6個入は2,400円')
n(K,'菓心おおすが',[I],'水羊羹（一粒国産栗入）1個','380円',UN,h('mizuyokan_004.jpg'),g('item0117'))
g=base('https://senbei.biz/products/');h=base(SHOPIFY+'0662/3235/3025/files/')
n(E,'越前海鮮倶楽部',[I],'甘えびから揚げせんべい 40g','993円','90日',h('esd-40_icon_f9ebf9e0-b62f-41ea-92c8-85e9f9449426.jpg'),g('esd'))
n(E,'越前海鮮倶楽部',[I],'極上甘えび姿そのまま焼 15g','1,188円','90日',h('amaebi-sugata-top.jpg'),g('l-12'))
n(E,'蕪村菴',[D],'海老サラダせんべい えび名月 10袋','692円','製造日より90日','https://okaki.itembox.cloud/product/005/000000000505/000000000505-01.jpg','https://www.buson-an.co.jp/c/gr117/gr125/b2154')
n(E,'蕪村菴',[D],'季のあじわい','3,780円','製造日より31日以上',*tk('0002301442'),'海老入りのあられを含む詰合せ')
kg=lambda i:('https://www.kogetsu.com/tsukitousagi/item-%s/img/detail_pht.jpg'%i,'https://www.kogetsu.com/tsukitousagi/item-%s/'%i);kb='「月とうさぎ」の商品。'
n(K,'鼓月',[D,T,I],'千寿どら 栗',U,'製造日より6日',*kg('senjudora-kuri'),kb+'1月31日まで','now')
n(K,'鼓月',[D,T,I],'新栗もち',U,'当日中',*kg('shinkurimochi'),kb+'1月31日まで','now')
n(E,'鼓月',[D,T,I],'せんべい（海老サラダ）',U,'製造日より120日',*kg('senbe_ebi'),kb+'通年。店頭のみ')
n(K,'鼓月',[D,T,I],'栗蒸羊羹',U,'当日中',*kg('kuriyokan'),kb+'12月25日で終了','end')
g=base('https://www.narumi-mochi.jp/product/')
n(K,'鳴海餅本店',[D,T,I],'栗上用',U,U,g('images/all-year_07_l.jpg'),g(''),'通年')
n(K,'鳴海餅本店',[D,T,I],'栗万寿 -極-',U,U,g('images/all-year_12_l.jpg'),g(''))
g=base('https://www.toyosu.co.jp/')
n(E,'かきたねキッチン',[D],'かきたね 海老マヨネーズ味 70g','497円',U,g('kakitanekitchen/libs-v2/img/product/stand/ebimayo_image.jpg'),g('kakitanekitchen/product/stand/'))
n(E,'あられとよす',[D],'かのか 10袋','1,080円',U,g('rakumidou/libs/img/product/kanoka/v3/item1.png'),g('rakumidou/product/kanoka.html'),'海老おかき入りの詰合せ')
n(E,'あられとよす',[D],'ななよせ 14袋','2,160円','製造日より31日以上',*tk('0002522181'),'海老を練り込んだ米菓を含む詰合せ')
n(E,'赤坂柿山',[I],'あ・ら・かしこ','1,080円','製造日より31日以上',*tk('0002499494'),'海老入りの詰合せ')
n(E,'赤坂柿山',[I],'あ・ら・かしこ 26枚','2,160円','製造日より31日以上',*tk('0002536231'),'海老入りの詰合せ')
g=base('https://www.mamemasa.co.jp/shopping/')
n(E,'豆政',[D,T,I],'海老ピー（計量売り）','410円〜',UN,g('up_img/1171260860-214974_1.jpg'),g('?scene_id=2'),'落花生を使った海老風味の豆菓子')
g=base('https://tawaraya.xbiz.jp/')
n(K,'俵屋吉富',[D,T,I],'干支栗羊羹（未）','1,080円','60日',g('html/upload/save_image/1019141054_6ad5a65e38b29.jpg'),g('products/detail/316'),'公式通販は品切れ','now')
n(K,'俵屋吉富',[D,T,I],'迎春菓（栗羊羹・紅羊羹）','1,296円','60日',g('html/upload/save_image/1019133725_6ad59e85c505a.jpg'),g('products/detail/315'),'公式通販は品切れ','now')
g=base('https://media.webcms-cdn.com/server2/upload_data/kanoucom/image/');u=base('https://kanou.com/gnaviplus/item/')
n(K,'叶 匠壽庵',[T],'あも（栗）1本','1,512円','製造日より30日',g('20250905153803.jpg.webp'),u('amokuri/'),'1月初旬まで','now')
n(K,'叶 匠壽庵',[T],'栗金団 3個入','2,160円','製造日より3日',g('20231113154046.jpg.webp'),u('gentei-kurikinton/'),'12月29〜31日の予定','now')
n(K,'老松',[D,I],'詰合せ（右近の橘・栗まんじゅう・香果餅）','4,546円','栗まんじゅうは45日','https://img09.shop-pro.jp/PA01042/321/product/163701663.jpg','https://oimatu.co.jp/?pid=163701663')
g=base('https://www.otoemon.com/shop/')
n(K,'足立音衛門',[D],'佳撰・栗のケーキ','5,780円',UN,g('images/detailed/14/k0139-pbox-c101l.jpg'),g('fytj-k0139-pbox/'),'通販価格')
n(K,'足立音衛門',[D],'栗のテリーヌと焼菓子4個','7,726円','テリーヌは冷蔵で約30日',g('images/detailed/30/g0386-b101l.jpg'),g('fytj-g0386-pbox/'),'通販価格')
g=base('https://samegai1803.itembox.cloud/product/000/');u=base('https://kameya-yoshinaga.com/c/brand/')
n(K,'亀屋良長',[I],'まろん marron','1,944円','届いた翌日まで（通販）',g('000000000099/000000000099-01.jpg'),u('satomifujita/sf0_00101_09b'),'伊勢丹京都店での販売を公式に明記。数に限りがあり予約推奨。高島屋の銘菓百選にもあり')
n(K,'亀屋良長',[I],'笑み福〈干支〉','1,620円',U,g('000000000079/000000000079-01.jpg'),u('kameyayoshinaga/ky4_02001_01b'),'栗・黒豆などをのせた迎春の羊羹','now')
n(K,'西尾八ッ橋',[I],'あんなま 栗 4個入','250円','1週間','https://www.8284.co.jp/imgex.cgi?p=98&f=30000390_2_11.jpeg','https://www.8284.co.jp/products/detail/30000390','季節商品。今の販売は店に確認')
n(K,'井筒八ッ橋本舗',[T,I],'夕子 渋皮煮栗あん・焼いもあん 10個入','680円','出荷日から12日以上','https://www.yatsuhashi.co.jp/img/product/yuko/y-winter-kurian-yakiimoan@2x.jpg','https://www.yatsuhashi.jp/fs/izutsu/gr14/gd105','通販の受付は1月27日まで','now')
n(K,'井筒八ッ橋本舗',[T,I],'小倉大納言善哉 詰め合わせ（小）',UN,UN,'https://www.yatsuhashi.co.jp/img/product/kyoogura/dainagon-s.png','https://www.yatsuhashi.co.jp/product/kyoogura.html','栗羊羹2個入り')
n(K,'亀屋陸奥',[I],'洲濱（やき栗）1袋','740円',U,'https://www.kameyamutsu.jp/_astro/suhama.GxiMJUIs_Zo3m5r.jpg','https://www.kameyamutsu.jp/products/list/','季節で種類が変わる。写真は別の種類の可能性あり')
n(K,'SHUKA（種菓）',[I],'SHUKA 丹波栗 ボックスレス 100g','3,000円','出荷日より20日以上',SHOPIFY+'0630/2108/8967/files/261017_SHUKA___SHUKA.png','https://shuka-kyoto.jp/products/tanba-chestnuts-boxless','秋冬限定','now')
n(K,'京煎堂',[I],'菜宝楽 15個入','3,996円','製造日より30日',*tk('0002064015'),'柚子・小倉・栗餡の詰合せ')
n(K,'赤福・五十鈴茶屋',[I],'燦マロン餅 5個入','1,200円',UN,'https://shop.akafuku.co.jp/img/item/50563/maron-1.jpg','https://shop.akafuku.co.jp/ic/sun')
n(K,'麻布かりんと',[D],'マロングラッセかりんと','486円',U,'https://gigaplus.makeshop.jp/azabukarinto/img/keirou_08present04.jpg','https://www.azabukarinto.com/view/page/keirounohi_gift','敬老の日の特集に掲載。今の販売は店に確認')
# 洋菓子
n(K,'ジュヴァンセル',[T,I],'竹取物語','4,320円','製造日より20日',*tk('0000001216'))
n(K,'ジュヴァンセル',[T,I],'竹取物語（姫）4箱','2,592円','製造日より30日',*tk('0002227321'))
n(K,'ジュヴァンセル',[T,I],'ダマンド ばにら','292円','30日','https://jouvencelle.jp/wp/wp-content/uploads/2025/04/a254c223ca3254b073c8ce6d2b572d71-300x300.jpg','https://jouvencelle.jp/chocolate/damand','栗入りのアーモンドケーキ')
n(K,'ジュヴァンセル',[T,I],'ダマンドトリオ 8個入','2,592円','製造日より30日',*tk('0002137762'),'栗入りの「ばにら」を含む3種')
g=base('https://www.antenor.jp/shared/img/products/');u=base('https://www.antenor.jp/products/')
n(K,'アンテノール',[D,I],'モンブラン','778円',U,g('img580_23cut_0901_01.jpg'),u('cake/cut.html'))
n(K,'アンテノール',[D,I],'渋皮栗のモンブランロール','2,430円',U,g('img580_25sai_0901_02.jpg'),u('cake/season.html'),'2027年5月31日まで','now')
n(K,'アンテノール',[D,I],'ショコラ・ショコラ 10個入','2,700円',U,g('25img580_ccm_25a.jpg'),u('gift/fw_assort.html'),'ショコラ・マローネを含む詰合せ')
g=base('https://www.henri-charpentier.com/wp-content/uploads/');u=base('https://www.henri-charpentier.com/products/')
n(K,'アンリ・シャルパンティエ',[T,I],'モンブラン','843円','当日中',g('2025/07/fb18ca9c9269b49ef519738de539427b.jpg'),u('cake/24086/'))
n(K,'アンリ・シャルパンティエ',[T,I],'モンブラン・スペシャリテ・アソート S','3,240円','発送時に21日以上',g('2026/09/2609_img4.jpg'),u('new-limited/22421/'),'通販のお届けは12月31日まで','now')
n(K,'アンリ・シャルパンティエ',[T,I],'丹波・栗おどるマロンケーキ 5個入','702円','発送時に21日以上',g('2024/09/a53a41a4e05d5b4f3d34b2f579a61774.jpg'),u('new-limited/19745/'),'10個入は1,350円')
n(K,'アンリ・シャルパンティエ',[T,I],'新春巻き（いちご・栗）',UN,UN,g('2024/12/c0679c5229da0384f3bfdd149a3df709.jpg'),u('cake/20511/'),'お正月の商品。販売日は店に確認')
n(K,'ジャン＝ポール・エヴァン',[I],'マロン グラッセ 3個','2,853円','発送日より約15日','https://www.jph-japon.co.jp/Contents/ProductImages/0/23gold_Boîte 3 marrons glacés_800_LL.jpg','https://www.jph-japon.co.jp/Form/Product/ProductDetail.aspx?shop=0&pid=994296','公式通販は売り切れ')
g=base('https://belamer.jp/cdn/shop/files/');u=base('https://belamer.jp/pages/')
n(K,'ベル アメール',[I],'ショコラモンブラン','832円',U,g('DSC4965-34.jpg'),u('gateau'),'和栗と渋皮栗を使用')
n(K,'ベル アメール',[I],'和栗のフォンダンショコラ','562円',U,g('DSC4984-52.jpg'),u('seasonal-items'),'季節商品')
n(K,'ベル アメール',[I],'キャラメルケーク＆マロンギフト S','3,456円',U,g('004.jpg'),u('gift'))
g=base('https://www.godiva.co.jp/')
n(K,'ゴディバ',[D,T,I],'モンブラン ショコラブラン＆フランボワーズ','853円',U,g('assets/img/items/chilledcake/MontBlanc_Chocotat_Blanc_Framboise.webp'),g('items/chilledcake.html'),'チルドケーキは一部店舗のみ')
n(K,'ゴディバ',[D,T,I],'ショコラモンブラン（ホール）','4,136円',U,g('marche/img/chocolat_mont_blanc/210906_1.webp'),g('items/cake.html'),'店舗価格。取り扱い店は公式で要確認')
n(K,'ヴィタメール',[D,T],'モンブラン','789円',U,'https://www.wittamer.jp/shared/img/products/23img580_p_mb.jpg','https://www.wittamer.jp/products/cake_petit.html')
n(K,'新宿高野',[T],'モンブラン','778円',U,'https://takano.jp/takano/wordpress/wp-content/uploads/2026/08/モンブラン.jpg','https://takano.jp/takano/product/detail/311519/')
g=base('https://konigs-krone.co.jp/wp-content/uploads/')
for nm,p,im,no in [('モンブランパフェ','637円','2020/04/モンブランパフェ-345x345.jpg',''),('もんぶらんタルト','1,890円','2020/07/モンブランタルト-345x345.jpg',''),('焼マロンタルト','1,404円','2022/02/ykmonttart_01n-345x345.jpg',''),('クラシックアルテナ','1,188円','2022/05/classicaltena_01-345x345.jpg','やわらかく煮た栗入り'),('ベーネン（栗）M','1,382円','2020/08/cid_DD7E5BA1-40AF-4178-96CB-AE083396F5A2-345x345.jpg','ハーフ691円、4分の1は389円'),('ベーネン（栗あずき）M','1,382円','2020/08/kuriazuki2-345x345.png','ハーフ691円、4分の1は389円')]:
    n(K,'ケーニヒスクローネ',[T,I],nm,p,U,g(im),'https://konigs-krone.co.jp/delivery/',no)
n(K,'五感',[T],'ええもん詰め合わせ 10個入（和栗5個）','2,484円','製造日より25日',*tk('0002507349'))
n(K,'五感',[T],'ひと粒栗入りショコラ 5個入','3,348円','製造日より31日以上',*tk('0000914601'))
n(K,'プレスバターサンド',[D,I],'バターサンド3種詰合せ（栗・宇治抹茶）','3,240円','お届け日を含め14日以上',*tk('0002514211'))
n(K,'メリーチョコレート',[D,T,I],'マロングラッセ','2,376円','製造日より31日以上',*tk('0001260909'))
g=base('https://www.akasaka-tops.co.jp/')
n(K,'トップス',[T],'モンブランパンナコッタ',UN,UN,g('img/next/cakelist/thumb-02_16.webp'),g('cake-list/?pop=cake-02_16'),'12月16日〜1月7日は販売休止','end')
g=base('https://gramercynewyork.itembox.cloud/item/images/cake/');u='https://www.gramercy-newyork.com/f/cakelist'
n(K,'グラマシーニューヨーク',[T,I],'ロッキーマウンテンハイ',U,U,g('rockymountainhigh_02.jpg'),u,'栗ペーストと栗餡を使用')
n(K,'グラマシーニューヨーク',[T,I],'クリームインチーズケーキ（和栗とくるみとチーズ）',U,U,g('waguri.jpg'),u)
g=base('https://www.kobe-fugetsudo.co.jp/')
n(K,'神戸風月堂',[D],'神戸ぶっせ（くり）1個','173円',U,g('img/sweets/bouchee/bouchee_kuri2022_kosou.png'),g('sweets/bouchee.html'),'8月下旬から期間限定。5個入は864円')
n(K,'ISHIYA G',[D],'美冬（ブルーベリー・キャラメル・マロン）6個入','986円','製造日を含む150日',SHOPIFY+'0601/7046/9562/files/2000x2000_6.png','https://shop.ishiya.co.jp/products/mifuyu_6')
n(K,'デメル',[T],'トリュフ 14粒入','6,480円','発送日から20日以上','https://demel.co.jp/shop/html/upload/save_image/0629184629_6a423ef5bdaf3.jpg','https://demel.co.jp/shop/products/detail/248','マロンガナッシュの「マローネン」を含む')
g=base('https://image.raku-uru.jp/01/18625/');u=base('https://shotani.com/');sn='ショウタニ公式通販の商品。伊勢丹での取り扱いは未確認'
n(K,'ラ コレクション ド ショウタニ',[I],'柚子おまろん 5個入','1,800円',UN,g('170/ゆずおまろん_5@2x_1634889211381_400.jpg'),u('item-list?categoryId=63387'),sn)
n(K,'ラ コレクション ド ショウタニ',[I],'ショコラ・ド・ジャポン','7,600円',UN,g('174/ショコラ・ド・ジャポン@2x_1634889399787_400.jpg'),u('item-list?categoryId=63399'),'和栗20粒入り。'+sn)
n(K,'ラ コレクション ド ショウタニ',[I],'モンブラン（ホール）','4,250円',UN,'',u('item-detail/1266530'),sn)
n(K,'シーキューブ',[I],'焼きティラミス マロンラテ 3個入','800円',U,'https://ccc-c3.jp/wp-content/uploads/2026/09/20260901_焼きティラミスマロンラテ_イメージ_横_高画像_1.jpg','https://ccc-c3.jp/2026/09/01/9021/','販売は9/1〜11/15','end')
n(K,'グラニースミス アップルパイ＆コーヒー',[T],'焼きモンブランのアップルパイ','740円',U,'https://grannysmith-pie.com/wp-content/uploads/2025/09/gs_SNS_261001_bakedmontblanc_01.jpg','https://grannysmith-pie.com/news/baked-mont-blanc-news/','京都店での販売を公式に明記。販売は10/1〜10/31','end')
n(K,'丸山珈琲',[I],'珈琲栗どら焼き 1個','600円',U,'https://shop.maruyamacoffee.com/cdn/shop/files/0610170009_62a2fa093f113.jpg','https://shop.maruyamacoffee.com/products/coffee-kuri-dorayaki','小布施堂の栗餡')
g=base('https://www.nakamuraken.co.jp/')
n(K,'中村軒',[I],'栗もち',UN,UN,g('publish2/wp-content/uploads/2015/02/9d2a5848649aa8ab13d8b20de18d96ac.jpg'),g('okashilist/okashi-aki/'),'秋のお菓子。伊勢丹では日替わり出店','end')
n(K,'塩芳軒',[I],'久里最中 1個','220円',U,'https://www.kyogashi.com/application/files/9214/4214/8333/img_item_02_a.jpg','https://www.kyogashi.com/introduction','刻み栗入りの餡')
upd('豆政','海老ピー',note='落花生・小麦・えび・大豆を使った豆菓子')
SH={D:('B1','https://www.daimaru.co.jp/kyoto/floor/b1f.html',{
'和菓子・米菓':'菓匠 清閑院／鼓月／俵屋吉富／老松／とらや／鶴屋吉信／笹屋伊織／あめんぼ堂／嵯峨嵐山 かみ舎楽／鳴海餅／坂角総本舖／聖護院八ッ橋／豆政／花一会／麻布かりんと／満月／福砂屋／京銘菓／京都吉兆／京月待庵／蕪村菴／林万昌堂／みやび堂／あられとよす／かきたねキッチン／祇をん ににぎ／中村藤吉本店／宗家 源吉兆庵／仙太郎',
'洋菓子':'足立音衛門／メリーチョコレート／レスポワール／神戸風月堂／パパブブレ／ピュアココトーキョー／京都祇園あのん／フーシェ／ガトーフーシェ／ゴンチャロフ／本髙砂屋／モロゾフ／トーキョー煎餅／プレスバターサンド／ヨックモック／ユーハイム／アトリエ ドゥ ゴディバ／ボンシャペリー／ROKUMEIKAN／ベルプラージュ／モンロワール／ヴィタメール／マールブランシュ／アンテノール／治一郎／ISHIYA G／ガトーフェスタ ハラダ',
'週替わり':'ウイークリーセレクトスイーツ／ウイークリーセレクトスイーツ はなれ'}),
T:('B1','https://www.takashimaya.co.jp/kyoto/departmentstore/floor/',{
'和菓子・米菓':'たねや／叶 匠壽庵／鳴海餅本店／仙太郎／鼓月／笹屋伊織／鶴屋吉信／俵屋吉富／末富／とらや／桂新堂／小倉山荘／丸久小山園／井筒八ッ橋本舗／聖護院八ッ橋総本店／満月／豆政／京菓匠／季節生菓子／福砂屋／菓寮 伊藤軒／御座候',
'洋菓子':'クラブハリエ／アトリエうかい／菓子ワビヤ／ハイドアンドアウェイ／新宿高野／ヴィタメール／マールブランシュ／ケーニヒスクローネ／スウィーツギャラリー オモタセ／ヨックモック／五感／ゴディバ／ジュヴァンセル／ブールミッシュ／バトンドール／ガレット オ ブール／ユーハイム／メリーチョコレート／モロゾフ エクラ京都／デメル／モンロワール／茶久利／アンリ・シャルパンティエ／グラマシーニューヨーク／イッキュウ',
'専門店ゾーン T8':'トップス／グラニースミス アップルパイ＆コーヒー','催事':'ポップアップステージ 01〜09（入替制）'}),
I:('B1','https://www.mistore.jp/store/kyoto/shops/foods/foods.html',{
'和菓子・米菓':'赤坂柿山／赤福・五十鈴茶屋／井筒八ッ橋／伊藤軒／SOU・SOU／UCHU wagashi／梅園 oyatsu／越前海鮮倶楽部／老松／小倉山荘／加賀麩 不室屋／亀屋陸奥／亀屋良永／亀屋良長／京都 かりんとう あめんぼ堂／京都祇園 あのん／京煎堂／祇をん ににぎ／鼓月／五建ういろ／笹屋伊織／三昇堂小倉／塩芳軒／七條甘春堂／SHUKA（種菓）／十代目伊兵衛菓舗／聖護院八ッ橋総本店／末富／SUETOMI AoQ／するがや祇園下里／仙太郎／千本玉寿軒／総本家 河道屋／田丸弥／俵屋吉富／長久堂／鶴屋𠮷信／といろ by Tawaraya Yoshitomi／とらや／西尾八ッ橋／二條若狭屋／林万昌堂／坂角総本舖／福砂屋／藤菜美／ぼうだい／豆政／満月／蜜香屋 TUTITO／緑寿庵清水／ロンドンヤ／亀屋友永／川端道喜／三條若狭屋',
'老舗 名店の味（◆は日替わり）':'◆今西軒／ゑびす屋加兵衛／かぎや政秋／◆亀屋粟義／祇園小石／祇園辻利／◆長五郎餅本舗／◆出町ふたば／◆中村軒／鳴海餅本店／文の助茶屋／◆美玉屋／アトリエやまこ／十勝菓子工房 菓音／パティシエ エス コヤマ／◆村上開新堂',
'洋菓子':'アンテノール／アンリ・シャルパンティエ／アンリ・シャルパンティエ-ハナレ-／菓心おおすが／カルビープラス／クラシカ／グラマシーニューヨーク／ケーニヒス クローネ／ゴディバ／彩果の宝石／サロンドロワイヤル京都／シーキューブ／ジャン＝ポール・エヴァン／ジュヴァンセル／中村藤𠮷本店／バターのいとこ／パティスリー菓響／ピエール・エルメ・パリ／プレスバターサンド／ベル アメール／マールブランシュ／名作絵本のクッキー缶セレクション／メリーチョコレート／モロゾフ／モンロワール／ユーハイム／ヨックモック／ヨーグルト フォーシーズンズ／ラ コレクション ド ショウタニ／ラ・メゾン・ジュヴォー／リビエール',
'洋特選':'シェドゥーブル／パティスリー アキト／パティスリー ア・テール／パティスリー Yuji／フォートナム・アンド・メイソン／丸山珈琲／ミセスブリッジス／メゾン・フェルベール','カフェ':'和栗専門 紗織','地下2階':'御座候'})}
import urllib.parse,re,collections
e=html.escape
q=lambda u:urllib.parse.quote(u,safe=":/?&=%@+,~#")
nm_=lambda x:x.replace(' ','').replace('𠮷','吉').replace('　','')
same=lambda a,b:nm_(a) in nm_(b) or nm_(b) in nm_(a)
names={x:[(c,w.lstrip('◆')) for c,v in SH[x][2].items() for w in v.split('／')] for x in SH}
for s in S:
    s.setdefault('t','')
    if s['shop']=='坂角総本舖' or 1:
        for x in s['st']:
            if not any(same(s['shop'],w) for c,w in names[x]):print('NO MATCH',x,s['shop'],file=sys.stderr)
G=collections.OrderedDict()
for s in S:G.setdefault(s['shop'],[]).append(s)
def cat(shop,st):
    for x in st:
        for c,w in names[x]:
            if same(shop,w):
                if c.startswith('老舗'):return '和菓子・せんべい'
                return '和菓子・せんべい' if c.startswith('和菓子') else '洋菓子'
C={'和菓子・せんべい':[], '洋菓子':[]}
for k,v in G.items():
    for s in v:assert s['st']==v[0]['st'],k
    C['和菓子・せんべい' if k=='京都祇園あのん' else cat(k,v[0]['st'])].append((k,v))
for v in C.values():v.sort(key=lambda z:-len(z[1]))
CL={D:'d',T:'t',I:'i'}
dep=lambda st:''.join(f'<span class="chip {CL[x]}">{x}</span>' for x in st)
MC={K:'kuri',E:'ebi'}
ST={'now':'<span class="chip now">季節限定</span>','end':'<span class="chip end">いまは販売期間外</span>'}
RK={'now':0,'':1,'end':2}
def val(l,v):
    return f'<div class="{"na" if v in(U,UN) else ""}"><dt>{l}</dt><dd>{e(v)}</dd></div>'
def card(s):
    pic=f'<img src="{e(q(s["img"]))}" alt="{e(s["name"])}" loading="lazy" referrerpolicy="no-referrer">' if s['img'] else '<span class="noimg">写真は商品ページで見られます</span>'
    return f'''<li class="card" data-k="{s['k']}" data-t="{s['t']}"><a class="pic" href="{e(q(s['url']))}" target="_blank" rel="noopener noreferrer">{pic}</a><div class="b"><p class="chips"><span class="chip {MC[s['k']]}">{s['k']}</span>{ST.get(s['t'],'')}</p><h4><a href="{e(q(s['url']))}" target="_blank" rel="noopener noreferrer">{e(s['name'])}</a></h4><dl>{val('値段',s['price'])}{val('賞味期限',s['exp'])}</dl>{'<p class="note">'+e(s['note'])+'</p>' if s['note'] else ''}</div></li>'''
idx={k:'s%d'%i for i,k in enumerate(G)}
body=nav=''
for c,L in C.items():
    body+=f'<section class="cat"><h2>{c}</h2>';nav+=f'<div class="ng"><p>{c}</p>'
    for k,v in L:
        v=sorted(v,key=lambda s:RK[s['t']])
        body+=f'<section class="shop" id="{idx[k]}" data-s="{" ".join(v[0]["st"])}"><header><h3>{e(k)}</h3>{dep(v[0]["st"])}<span class="cnt"></span></header><ul class="grid">{"".join(map(card,v))}</ul></section>'
        nav+=f'<a href="#{idx[k]}">{e(k)}<span></span></a>'
    body+='</section>';nav+='</div>'
def lists():
    o=''
    for st,(f,u,g) in SH.items():
        o+=f'<section class="store"><h3>{dep([st])}<a href="{u}" target="_blank" rel="noopener noreferrer">公式フロア情報</a></h3>'
        for c,v in g.items():
            L=v.split('／');o+=f'<h4>{c}（{len(L)}）</h4><p class="names">'
            for w in L:
                r=next((k for k in G if st in G[k][0]['st'] and same(k,w.lstrip('◆'))),None)
                o+=f'<a class="hit" href="#{idx[r]}">{e(w)}</a>' if r else f'<span>{e(w)}</span>'
            o+='</p>'
        o+='</section>'
    return o
NF='満月、福砂屋、御座候、UCHU wagashi、不室屋、三昇堂小倉、七條甘春堂、緑寿庵清水、末富、中村藤吉本店、三條若狭屋、するがや祇園下里、花一会、みやび堂、彩果の宝石、バターのいとこ、シェドゥーブル、ROKUMEIKAN、モンロワール、ガトーフェスタ ハラダ、フーシェ、クラブハリエ、ハイドアンドアウェイ、パティスリー ア・テール、聖護院八ッ橋総本店（「旬菓くり」は「みかん」に切替済み）、亀屋良永、田丸弥、藤菜美、嵯峨嵐山 かみ舎楽、京都 かりんとう あめんぼ堂'
BL='五建ういろ（公式サイトに接続できず）、河道屋（栗の商品は見当たらず、一部ページのみ確認）、祇園小石、ロンドンヤ、ボンシャペリー（公式通販が開けず）、かぎや政秋、サロンドロワイヤル京都、亀屋友永（公式サイトが見つからず）、ゑびす屋加兵衛、茶久利、十代目伊兵衛菓舗、ガレット オ ブール、イッキュウ、ピュアココトーキョー、トーキョー煎餅、クラシカ、ヨーグルト フォーシーズンズ、ミセスブリッジス、リビエール'
EX='長五郎餅本舗の栗餅（百貨店で数量限定と公式に記載）、ヨックモックのサブレ マロン（秋限定）、治一郎のマロンケーキ、モロゾフのレーヴ・ドゥ・フロマージュ（マロン）、ユーハイムの和栗きんとんモンブラン（10月に限定販売）、ピエール・エルメ・パリのマカロン「ポンポーザ」（マロンクリーム入り）、パティスリー アキトの和栗のミルクジャム、パティシエ エス コヤマの栗のお菓子'
_all=NF+'、'+BL+'、'+EX
LO=[]
for x in SH:
    for c,w in names[x]:
        if '入替' in w or 'ウイークリー' in w or w in('京菓匠','季節生菓子','京銘菓','あめんぼ堂','聖護院八ッ橋','加賀麩 不室屋','総本家 河道屋','名作絵本のクッキー缶セレクション') or w in LO or any(same(k,w) for k in G) or nm_(w) in nm_(_all):continue
        LO.append(w)
CSS='''
.tabs{display:flex;gap:8px;margin:0 0 18px}.tabs a{padding:9px 18px;border-radius:99px;border:1px solid var(--line);text-decoration:none;color:var(--ink);font-weight:700}.tabs a[aria-current]{background:var(--ink);color:#fff;border-color:var(--ink)}.ar{background:#2f4a5c;color:#fff}
:root{--ink:#22242a;--sub:#5d626d;--line:#dcdfe5;--soft:#f3f4f7;--link:#1d4f91;--d:#0b6b4f;--t:#7b3fa0;--i:#1f5fbf}
*{box-sizing:border-box}html{scroll-padding-top:130px}body{margin:0;background:#fff;color:var(--ink);font:15px/1.65 "Hiragino Sans","Noto Sans JP",sans-serif}
main{max-width:1320px;margin:auto;padding:28px 24px 64px}h1{font-size:28px;line-height:1.35;margin:0 0 8px}h2{font-size:22px;margin:0 0 8px}p{margin:0 0 8px}a{color:var(--link)}.lead{color:var(--sub);max-width:72ch}
.chip{display:inline-block;font-size:12px;font-weight:700;line-height:1;padding:5px 9px;border-radius:99px;white-space:nowrap}
.d{background:var(--d);color:#fff}.t{background:var(--t);color:#fff}.i{background:var(--i);color:#fff}
.kuri{background:#f4cf7c;color:#4a2f00}.ebi{background:#ffb7a3;color:#6d1500}.now{background:#fff;color:#22643c;box-shadow:inset 0 0 0 1px #22643c}.end{background:#e4e6ea;color:#4c515b}
.bar{position:sticky;top:0;background:#fff;display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line);z-index:2;margin-top:16px}.bar div{display:flex;gap:6px}
button{font:inherit;font-size:14px;padding:7px 14px;border:1px solid var(--line);border-radius:99px;background:#fff;color:var(--ink);cursor:pointer}button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink);font-weight:700}
button.bd[aria-pressed=true]{background:var(--d);border-color:var(--d)}button.bt[aria-pressed=true]{background:var(--t);border-color:var(--t)}button.bi[aria-pressed=true]{background:var(--i);border-color:var(--i)}button.bk[aria-pressed=true]{background:#f4cf7c;color:#4a2f00;border-color:#f4cf7c}button.be[aria-pressed=true]{background:#ffb7a3;color:#6d1500;border-color:#ffb7a3}
label{font-size:14px;display:flex;gap:6px;align-items:center}button:focus-visible,a:focus-visible,summary:focus-visible{outline:2px solid var(--link);outline-offset:2px}#n{color:var(--sub);font-size:14px}
.lay{display:grid;grid-template-columns:220px minmax(0,1fr);gap:36px;margin-top:24px}nav{position:sticky;top:84px;max-height:calc(100vh - 100px);overflow:auto;align-self:start;font-size:13px}nav summary{display:none}.ng p{font-weight:700;margin:0 0 4px}.ng{margin-bottom:16px}nav a{display:flex;justify-content:space-between;gap:8px;padding:3px 8px 3px 0;color:var(--ink);text-decoration:none}nav a:hover{text-decoration:underline}nav a span{color:var(--sub)}
.cat{margin-bottom:56px}.shop{padding:20px 0 28px;border-top:1px solid var(--line)}.shop header{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-bottom:14px}.shop h3{font-size:19px;margin:0 8px 0 0;line-height:1.4}.cnt{color:var(--sub);font-size:13px;margin-left:4px}
.grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px}.card{border:1px solid var(--line);border-radius:8px;overflow:hidden;display:flex;flex-direction:column}[hidden]{display:none!important}
.pic{display:block;background:var(--soft)}.card img,.noimg{display:block;width:100%;aspect-ratio:4/3;object-fit:contain}.noimg{display:grid;place-items:center;font-size:13px;padding:12px;text-align:center}.card[data-t=end] img{opacity:.55}
.b{padding:12px 14px 14px}.chips{display:flex;flex-wrap:wrap;gap:4px;margin:0 0 8px}.card h4{font-size:15px;line-height:1.5;margin:0 0 8px}.card h4 a{color:inherit;text-decoration:none}.card h4 a:hover{text-decoration:underline}
dl{margin:0;font-size:14px}dl div{display:grid;grid-template-columns:5em 1fr}dt{color:var(--sub)}dd{margin:0;font-weight:700}.na dd{font-weight:400;color:var(--sub)}.note{font-size:13px;line-height:1.55;color:var(--sub);margin:8px 0 0}
.stores{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:32px}.store h3{margin:0;display:flex;gap:10px;align-items:center;font-size:13px;font-weight:400}.store h3 .chip{font-size:15px;padding:7px 13px}.store h4{font-size:14px;margin:16px 0 6px}.names{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:14px}.hit{font-weight:700}.rest{margin:0 0 48px;max-width:80ch}.rest h3{font-size:16px;margin:16px 0 4px}
@media(max-width:820px){html{scroll-padding-top:170px}main{padding:20px 14px 48px}h1{font-size:23px}.lay{display:block}nav{position:static;max-height:none;border:1px solid var(--line);border-radius:8px;margin-bottom:24px;padding:10px 12px;font-size:14px}nav summary{display:block;font-weight:700;cursor:pointer}.ng{margin:10px 0}nav a{padding:6px 0}.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.b{padding:10px}dl div{grid-template-columns:1fr}button{padding:6px 11px;font-size:13px}.bar{gap:8px 12px}}
'''
JS='''const f={k:'',s:''},H=document.getElementById('h');function go(){let n=0,m=0;document.querySelectorAll('.shop').forEach(s=>{const so=!f.s||s.dataset.s.split(' ').includes(f.s);let c=0;s.querySelectorAll('.card').forEach(x=>{const ok=(!f.k||x.dataset.k===f.k)&&!(H.checked&&x.dataset.t==='end');x.hidden=!ok;c+=ok});const on=so&&c>0;s.hidden=!on;s.querySelector('.cnt').textContent=c+'品';const a=document.querySelector('nav a[href="#'+s.id+'"]');a.hidden=!on;a.lastElementChild.textContent=c;if(on){n+=c;m++}});document.querySelectorAll('.cat').forEach(c=>c.hidden=!c.querySelector('.shop:not([hidden])'));document.querySelectorAll('.ng').forEach(c=>c.hidden=!c.querySelector('a:not([hidden])'));document.getElementById('n').textContent=m+'店・'+n+'品'}
document.querySelectorAll('.bar button').forEach(b=>b.onclick=()=>{const g=b.parentElement;f[g.dataset.f]=b.dataset.v;g.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));go()});H.onchange=go;const N=document.querySelector('nav details');if(innerWidth<=820)N.open=false;
document.querySelectorAll('.hit').forEach(a=>a.onclick=()=>{H.checked=false;document.querySelectorAll('.bar button[data-v=""]').forEach(b=>b.click())});go()'''
bt=lambda v,l,c='',p='false':f'<button class="{c}" aria-pressed="{p}" data-v="{v}">{l}</button>'
tabs=lambda i:'<div class="tabs">'+''.join(f'<a href="{h}"{" aria-current=page" if i==j else ""}>{l}</a>' for j,(h,l) in enumerate([('index.html','デパ地下の栗・エビ'),('all.html','デパ地下の全商品'),('machi.html','街のお店の栗・エビ')]))+'</div>'
doc=f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>京都デパ地下 栗・エビのお菓子</title><meta name="robots" content="noindex,nofollow"><meta name="description" content="大丸・高島屋・伊勢丹のお店ごとに、写真・値段・賞味期限をまとめました。"><meta property="og:title" content="京都デパ地下 栗またはエビのお菓子"><meta property="og:description" content="大丸・高島屋・伊勢丹のお店ごとに、写真・値段・賞味期限をまとめました。"><meta property="og:type" content="website"><style>{CSS}</style></head><body><main>{tabs(0)}<h1>京都デパ地下 栗またはエビのお菓子</h1><p class="lead">大丸京都店、京都高島屋、ジェイアール京都伊勢丹に売り場があるお店の商品です。値段は税込で、2026年12月30日に主に各店の公式サイトで確認しました。店名の横の色つきチップは、そのお店の売り場がある百貨店です。商品ごとの店頭在庫は確認していません。</p>
<div class="bar"><div data-f="s">{bt('','3店すべて','','true')}{bt(D,D,'bd')}{bt(T,T,'bt')}{bt(I,I,'bi')}</div><div data-f="k">{bt('','栗とエビ','','true')}{bt(K,K,'bk')}{bt(E,E,'be')}</div><label><input type="checkbox" id="h">販売期間外を隠す</label><span id="n" aria-live="polite"></span></div>
<div class="lay"><nav aria-label="お店へ移動"><details open><summary>お店を選ぶ</summary>{nav}</details></nav><div>{body}
<section class="rest"><h2>上の一覧に載せていないお店</h2><h3>公式で栗・エビのお菓子が見つからなかった</h3><p>{NF}</p><h3>公式サイトを十分に確認できなかった</h3><p>{BL}</p><p>次のお店は、公式サイトを開けなかったか、一部のページしか確認できていません。{'、'.join(LO)}</p><h3>商品はあるが、値段や今の販売を確認できなかった</h3><p>{EX}</p></section>
<section><h2>スイーツ売り場のお店一覧</h2><p class="lead">リンクになっている店名を押すと、商品の場所へ移動します。◆は日替わりです。大丸と高島屋はフロア図の画像から店名を読み取りました。</p><div class="stores">{lists()}</div></section></div></div></main><script>{JS}</script></body></html>'''
open(sys.argv[1],'w').write(doc)
print(LO);print(len(S),'栗',sum(s['k']==K for s in S),'エビ',sum(s['k']==E for s in S),'店',len(G),'終了',sum(s['t']=='end' for s in S),{x:sum(x in v[0]['st'] for v in G.values()) for x in SH})
print({c:[k for k,_ in L] for c,L in C.items()})
print('値段なし',sum(s['price'] in(U,UN) for s in S),'期限なし',sum(s['exp'] in(U,UN) for s in S))

# 街のお店（デパ地下以外）のページ。データは machi.py
import os
MP=os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'machi.html')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'machi.py')).read())

# デパ地下の全商品のページ。データは all-data.js、ページの形は allpage.py
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'allpage.py')).read())
