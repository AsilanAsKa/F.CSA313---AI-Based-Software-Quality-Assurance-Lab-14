# Ажил 3 — Playwright Locator эвдрэл ба засвар

## AI хэрэгслийн мэдээлэл
- AI туслах: ChatGPT
- Загвар: GPT-6
- Огноо: 2026-12-16

## Prompt 1 — Locator эвдрэлийг шинжлэх

Хуучин Playwright locator:
    await page.locator('#loginBtn').click();

Шинэ HTML:
    <form class="auth-form">
      <input name="user_email" type="email">
      <input name="user_password" type="password">
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>

Асуулт:
1. Locator яагаад эвдэрсэн бэ?
2. Шинэ HTML-д тогтвортой ажиллах locator санал болго.
3. Semantic locator ашиглахын давуу талыг тайлбарла.

## AI-ийн санал болгосон хариулт

Шинэ HTML-д id="loginBtn" байхгүй болсон тул хуучин locator
товчийг олж чадахгүй.

Санал болгосон locator:

    await page.getByRole('button', { name: 'Нэвтрэх' }).click();

Энэ locator нь товчны role болон accessible name-д тулгуурлана.

## Prompt 2 — Туршилтын хувилбарууд

Playwright ашиглан дараах хувилбаруудыг шалгах тест санал болго:
1. demo-v1.html дээр ID locator ажиллах.
2. demo-v2.html дээр ID locator эвдрэх.
3. demo-v2.html дээр semantic locator ажиллах.
4. Хоёр хувилбарт semantic locator ажиллах эсэхийг шалгах.

## Оюутны хэрэгжүүлэлт

AI-ийн санал болгосон semantic locator-ийг tests_pw/login.spec.ts
файлд гараар оруулж туршсан.

Энэ нь Playwright-ийн автоматаар self-healing хийх функц биш,
AI-ийн санал болгосон locator replacement юм.

## Үр дүн

- results/pw-v1.txt — ID locator амжилттай.
- results/pw-v2-broken.txt — ID locator эвдэрсэн.
- results/pw-v2-healed.txt — Шинэ semantic locator амжилттай.
- results/pw-semantic-v1.txt — Semantic locator амжилттай.
- results/pw-semantic-v2.txt — Semantic locator амжилттай.

## Дүгнэлт

ID locator нь HTML-ийн ID өөрчлөгдөхөд эвдэрч болохыг туршилтаар
харуулсан. Харин getByRole() locator нь товчны role болон нэрэнд
суурилдаг тул хоёр HTML хувилбарт ажилласан. Semantic locator
ашиглах нь тестийг HTML-ийн дотоод бүтэц, CSS class-аас бага
хамааралтай болгодог.
