"use client";

import { FormEvent, Fragment, useEffect, useRef, useState } from "react";
import { Send, X } from "lucide-react";
import Image from "next/image";
import { usePathname } from "next/navigation";
import { apiUrl } from "./dashboard/formato";

// O servidor não guarda a conversa: cada pergunta leva as últimas mensagens como contexto.
const HISTORICO_MAXIMO = 10;
const TAMANHO_MAXIMO_HISTORICO = 4000;
const ROTAS_PUBLICAS = new Set(["/login", "/cadastro"]);

type ChatMessage = {
  role: "assistant" | "user";
  text: string;
  // Saudação e avisos de falha são só da tela; não vão para o modelo.
  local?: boolean;
};

const SAUDACAO_INICIAL: ChatMessage = {
  role: "assistant",
  text: "Olá! Sou a Felicia. Posso responder perguntas sobre os dados de inflação do InflaTrack.",
  local: true,
};

function renderizarMensagem(texto: string) {
  const linhas = texto.split("\n");
  return linhas.map((linha, indiceLinha) => (
    <Fragment key={indiceLinha}>
      {linha.split(/(\*\*[^*]+\*\*)/g).map((trecho, indiceTrecho) =>
        trecho.startsWith("**") && trecho.endsWith("**") && trecho.length > 4 ? (
          <strong key={indiceTrecho}>{trecho.slice(2, -2)}</strong>
        ) : (
          <Fragment key={indiceTrecho}>{trecho}</Fragment>
        ),
      )}
      {indiceLinha < linhas.length - 1 && <br />}
    </Fragment>
  ));
}

function historicoParaEnviar(messages: ChatMessage[]) {
  return messages
    .filter((item) => !item.local)
    .slice(-HISTORICO_MAXIMO)
    .map(({ role, text }) => ({ role, text: text.slice(0, TAMANHO_MAXIMO_HISTORICO) }));
}

export default function FeliciaChat() {
  const pathname = usePathname();
  if (ROTAS_PUBLICAS.has(pathname)) return null;
  return <FeliciaChatInterno />;
}

function FeliciaChatInterno() {
  const [open, setOpen] = useState(false);
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<ChatMessage[]>([SAUDACAO_INICIAL]);
  const [sending, setSending] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (open) inputRef.current?.focus();
  }, [open]);

  useEffect(() => {
    // Outras telas (como a aba Produtos) abrem o chat disparando "felicia:abrir".
    const abrir = () => setOpen(true);
    window.addEventListener("felicia:abrir", abrir);
    return () => window.removeEventListener("felicia:abrir", abrir);
  }, []);

  useEffect(() => {
    if (!open) return;

    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") setOpen(false);
    }

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [open]);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const text = message.trim();
    if (!text || sending) return;

    const history = historicoParaEnviar(messages);
    setMessages((current) => [...current, { role: "user", text }]);
    setMessage("");
    setSending(true);

    let reply: ChatMessage = {
      role: "assistant",
      text: "Não consegui falar com o servidor. Tente de novo em instantes.",
      local: true,
    };
    try {
      const response = await fetch(`${apiUrl}/chat`, {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text, history }),
      });
      const body = await response.json().catch(() => null);
      if (response.ok && typeof body?.reply === "string") {
        reply = { role: "assistant", text: body.reply };
      } else if (typeof body?.detail === "string") {
        reply = { ...reply, text: body.detail };
      }
    } catch {
      // mantém a mensagem padrão de falha de rede
    }
    setMessages((current) => [...current, reply]);
    setSending(false);
  }

  return (
    <>
      {open && (
        <section
          className="felicia-chat-modal"
          role="dialog"
          aria-modal="true"
          aria-labelledby="felicia-chat-title"
        >
          <header className="felicia-chat-header">
            <div className="felicia-chat-person">
              <Image
                src="/Felicia.svg"
                alt=""
                width={40}
                height={40}
                aria-hidden="true"
              />
              <div>
                <strong id="felicia-chat-title">Felicia</strong>
                <span>Assistente InflaTrack</span>
              </div>
            </div>
            <button
              type="button"
              className="felicia-chat-close"
              aria-label="Fechar conversa"
              onClick={() => setOpen(false)}
            >
              <X size={18} aria-hidden="true" />
            </button>
          </header>

          <div className="felicia-chat-messages" aria-live="polite">
            {messages.map((item, index) => (
              <div
                className={`felicia-chat-message felicia-chat-message-${item.role}`}
                key={`${item.role}-${index}`}
              >
                {renderizarMensagem(item.text)}
              </div>
            ))}
          </div>

          <form className="felicia-chat-form" onSubmit={handleSubmit}>
            <input
              ref={inputRef}
              value={message}
              onChange={(event) => setMessage(event.target.value)}
              maxLength={2000}
              placeholder="Digite sua pergunta..."
              aria-label="Mensagem para a Felicia"
            />
            <button type="submit" aria-label="Enviar mensagem" disabled={!message.trim() || sending}>
              <Send size={17} aria-hidden="true" />
            </button>
          </form>
        </section>
      )}

      <button
        type="button"
        className="felicia-chat-trigger"
        aria-label={open ? "Fechar conversa com a Felicia" : "Abrir conversa com a Felicia"}
        aria-expanded={open}
        onClick={() => setOpen((current) => !current)}
      >
        <Image
          src="/Felicia.svg"
          alt=""
          width={68}
          height={68}
          aria-hidden="true"
        />
      </button>
    </>
  );
}
