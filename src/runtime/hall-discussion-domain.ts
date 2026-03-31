export type HallDiscussionDomain =
  | "engineering"
  | "creative"
  | "analysis"
  | "product"
  | "research"
  | "operations"
  | "general";

interface DomainSignal {
  pattern: RegExp;
  weight: number;
}

const DOMAIN_SIGNAL_MAP: Record<Exclude<HallDiscussionDomain, "general">, DomainSignal[]> = {
  engineering: [
    { pattern: /(代碼|編程|開發|工程|接口|api|bug|debug|fix|implement|build|frontend|backend|repo|system)/i, weight: 4 },
    { pattern: /(測試|test|lint|deploy|發佈腳本|服務端|前端頁面|數據庫|schema|migration)/i, weight: 3 },
  ],
  creative: [
    { pattern: /(動畫|動效|animation|motion|storyboard|分鏡|腳本|style frame|視覺語言|品牌|創意)/i, weight: 4 },
    { pattern: /(海報|設計稿|視覺稿|art direction|創意方向|敘事體驗)/i, weight: 3 },
    { pattern: /(visual|可視化)/i, weight: 1 },
  ],
  analysis: [
    { pattern: /(數據|圖表|dashboard|指標|分析|insight|metric|analytics)/i, weight: 3 },
    { pattern: /(可視化|visualization|narrative|storytelling with data)/i, weight: 2 },
  ],
  product: [
    { pattern: /(產品|發佈|roadmap|增長|launch|go[- ]to[- ]market|workflow|feature|scope|success criteria)/i, weight: 3 },
    { pattern: /(用戶|體驗|user problem|需求範圍|優先級|產品方向)/i, weight: 1 },
  ],
  research: [
    { pattern: /(調研|research|benchmark|study|compare|調查|訪談|洞察|評估|研究問題)/i, weight: 4 },
    { pattern: /(證據|evidence|結論結構|假設|synthesis|調查視角|研究框架)/i, weight: 3 },
  ],
  operations: [
    { pattern: /(運營|流程|排期|runbook|support|審批|交接|上線|通知|治理)/i, weight: 3 },
    { pattern: /(handoff|handover|流程設計|責任邊界|試運行|值班|incident)/i, weight: 2 },
  ],
};

const DOMAIN_TIE_BREAK_ORDER: HallDiscussionDomain[] = [
  "engineering",
  "research",
  "creative",
  "analysis",
  "product",
  "operations",
  "general",
];

export function inferHallDiscussionDomainFromText(source: string): HallDiscussionDomain {
  const normalized = source.toLowerCase();
  const scored = Object.entries(DOMAIN_SIGNAL_MAP).map(([domain, signals]) => ({
    domain: domain as HallDiscussionDomain,
    score: signals.reduce((total, signal) => total + (signal.pattern.test(normalized) ? signal.weight : 0), 0),
  }));
  const bestScore = scored.reduce((max, item) => Math.max(max, item.score), 0);
  if (bestScore <= 0) return "general";
  const candidates = scored
    .filter((item) => item.score === bestScore)
    .map((item) => item.domain);
  return DOMAIN_TIE_BREAK_ORDER.find((domain) => candidates.includes(domain)) ?? "general";
}
