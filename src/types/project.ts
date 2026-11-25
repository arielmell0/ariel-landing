export interface ProjectPrint {
  src: string;
  subsystem?: string;
  category?: string;
  tag?: string;
  caption: string;
}

export interface CuratedProject {
  slug: string;
  htmlFile: string;
  x?: number;
  mobileX?: number;
  id: string;
  title: string;
  badgeTitle: string;
  badgeCategory: string;
  subtitle: string;
  client: string;
  timeline: string;
  role: string;
  stack: string;
  outcome: string;
  ndaNote: string;
  coverPath: string;
  coverSrc: string;
  ratingBadgePath?: string | null;
  ratingBadgeSrc?: string | null;
  paragraphs: string[];
  prints: ProjectPrint[];
}
