// Manda por correo un código para cambiar la contraseña.
// Necesita dos secretos en Supabase: CORREO_USUARIO y CORREO_CLAVE (en Gmail, una «contraseña de aplicación»).
// CORREO_SERVIDOR es opcional; si falta, se usa smtp.gmail.com.
import { createClient } from "npm:@supabase/supabase-js@2";
import nodemailer from "npm:nodemailer@7";

const ORIGENES = ["https://orivexy.github.io", "http://127.0.0.1:8766"];
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });

const CARTAS: Record<string, [string, string, string]> = {
  es: ["es tu código de Bugi", "Escribe este código en Bugi para elegir una contraseña nueva:", "Caduca en una hora. Si no lo has pedido tú, no hagas nada: tu contraseña sigue igual."],
  en: ["is your Bugi code", "Type this code in Bugi to choose a new password:", "It expires in one hour. If you didn’t ask for it, do nothing: your password hasn’t changed."],
  pt: ["é o seu código do Bugi", "Digite este código no Bugi para escolher uma senha nova:", "Ele expira em uma hora. Se não foi você que pediu, não faça nada: sua senha continua a mesma."],
  fr: ["est ton code Bugi", "Écris ce code dans Bugi pour choisir un nouveau mot de passe :", "Il expire dans une heure. Si tu ne l’as pas demandé, ne fais rien : ton mot de passe n’a pas changé."],
};

async function huella(texto: string) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")! + texto));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("").slice(0, 32);
}

Deno.serve(async (req) => {
  const origen = req.headers.get("origin") ?? "";
  const cab = {
    "Access-Control-Allow-Origin": ORIGENES.includes(origen) ? origen : ORIGENES[0],
    "Access-Control-Allow-Headers": "authorization, apikey, content-type",
    "Access-Control-Allow-Methods": "POST",
    "Vary": "Origin",
    "Content-Type": "application/json",
  };
  const di = (codigo: string, estado: number) => new Response(JSON.stringify({ codigo }), { status: estado, headers: cab });
  if (req.method === "OPTIONS") return new Response(null, { headers: cab });
  if (req.method !== "POST") return di("metodo", 405);
  let d: Record<string, unknown>;
  try { d = await req.json(); } catch { return di("datos", 400); }
  const correo = typeof d?.correo === "string" ? d.correo.trim().toLowerCase() : "";
  if (correo.length > 200 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(correo)) return di("correo", 400);
  const usuario = Deno.env.get("CORREO_USUARIO"), clave = Deno.env.get("CORREO_CLAVE");
  if (!usuario || !clave) return di("sin_correo", 503);

  // Como mucho 8 por hora desde una conexión y 8 por hora a un mismo buzón
  const ip = (req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim() || "nadie";
  for (const quien of ["recupera-ip:" + ip, "recupera-buzon:" + correo]) {
    const { data: puede, error } = await db.rpc("puede_registrarse", { p_quien: await huella(quien) });
    if (error) return di("servidor", 500);
    if (!puede) return di("limite", 429);
  }

  const { data, error } = await db.auth.admin.generateLink({ type: "recovery", email: correo });
  if (error) return error.code === "user_not_found" || error.status === 404 ? di("ok", 200) : di("servidor", 500);
  const codigo = data.properties.email_otp;
  const [asunto, antes, despues] = CARTAS[typeof d.idioma === "string" && Object.hasOwn(CARTAS, d.idioma) ? d.idioma : "es"];
  try {
    const cartero = nodemailer.createTransport({ host: Deno.env.get("CORREO_SERVIDOR") || "smtp.gmail.com", port: 465, secure: true, auth: { user: usuario, pass: clave } });
    await cartero.sendMail({
      from: { name: "Bugi", address: usuario }, to: correo, subject: `${codigo} ${asunto}`, text: `${antes}\n\n${codigo}\n\n${despues}`,
      html: `<div style="font:18px/1.5 Arial,sans-serif;color:#14203B;max-width:440px;margin:0 auto;padding:24px"><p style="font-size:30px;font-weight:bold;color:#1F5BFF;margin:0 0 16px">bugi</p><p style="margin:0">${antes}</p><p style="font:bold 36px Consolas,monospace;letter-spacing:6px;background:#FFCB1F;border-radius:16px;padding:18px;text-align:center;margin:20px 0">${codigo}</p><p style="font-size:16px;color:#5A6580;margin:0">${despues}</p></div>`,
    });
  } catch (e) {
    console.error("correo", (e as { code?: string }).code ?? "fallo");
    return di("cartero", 502);
  }
  return di("ok", 200);
});
