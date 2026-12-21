"""Generate datapackage.json (the machine-readable codebook). Edit this file, not the JSON; run from the repo root: python scripts/make_datapackage.py"""
import json, os
S=lambda name, desc, **kw: dict(name=name, type=kw.pop('type','string'), description=desc, **kw)
def enum(vals): return {'enum': vals}
LIST=dict(type='list', delimiter=';', itemType='string')
SLOT_PAT=r'^\d+(;\d+)*$'
FAMILIES=['modern_eight','near_modern','moreri_eight','moreri_eight_variant','nine_F7','nine_H6','nine_B7','nine_E9','barons_sixth','barons_sixth_variant','larousse_eight','german_six','gibbon_seven','frederick_fifth_seven','frederick_fifth_seven_variant','other','stated_only','none']
FRAMES=['strand_a_fr_en', 'strand_a_de', 'roots_1675_1771', 'strand_b_fr_1800_1842', 'strand_b_de_1780_1860', 'strand_c_sweep', 'strand_c_gallica', 'michaud_editions', 'strand_d_en', 'panel_1770_1930', 'school_series', 'd2_reference_en', 'd2_school_en', 'd2_popular_en', 'd2_scholarly_en', 'd2_church_en', 'e_canon', 'e_chronology', 'e_school', 'e_reference', 'e_reference_gaps', 'e_pre1639', 'strand_e_sweep', 'strand_e_thread', 'f_papal', 'f_turk', 'f_sources', 'f_orders', 'f_calendar', 'f_chronicle', 'f_medieval', 'strand_f_citation', 'strand_f_sweep', 'g_exam', 'g_ref', 'g_school', 'g_prog', 'g_scholar', 'g_catholic', 'strand_g_citation', 'strand_g_sweep', 'h_ref', 'h_school', 'h_church', 'h_scholar', 'h_transl', 'strand_h_sweep', 'i_ref', 'i_school', 'i_church', 'i_scholar', 'i_transl', 'strand_i_sweep', 'j_ref', 'j_school', 'j_church', 'j_scholar', 'j_transl', 'strand_j_sweep', 'k_school', 'k_ref', 'strand_d3_sweep', 'periodicals_1814_1822']
GENRES=['Reference','School','Popular history','Popular history (juvenile)','Scholarship','Church and national history','Church history','Universal history','Universal history (translation)','History','History (translation)','Chronology','Syllabus','Catalog','Other']
PASSES=['review', 'citation', 'german', 'four-language', 'origin', 'strand_a', 'strand_b', 'strand_d', 'strand_d2', 'panel', 'strand_c', 'strand_e', 'strand_f', 'michaud_editions', 'strand_g', 'strand_h', 'strand_i', 'strand_j', 'strand_k', 'strand_d3', 'periodicals']
VERIF=['full_text','contents','snippet','paper_table','secondary','unverified']
EXP=['E1','E2','E3','H6','C','CH','NAV','D','F','B','L1','L2','E']
DATE=r'^\d{4}-\d{2}-\d{2}$'

works_fields=[
 S('work_id','Stable id, never reused: legacy year-slug, or the prefix of the strand or frame (sa-, sb-, sd-, sd2-, pn-fr-, ...)',constraints={'required':True,'unique':True,'pattern':r'^[a-z0-9][a-z0-9.\-]*$'}),
 S('alt_ids','Ids of rows merged into this one (the same edition recorded twice); resolve old ids through reconciliation/id_map.csv',**LIST),
 S('source_tables','Pre-merge tables the row came from (archived in data/archive/2026-11-28-pre-reconciliation/)',**LIST),
 S('label','Short display title',constraints={'required':True}),
 S('author','As on the title page; translators and editors noted'),
 S('work','Full title as read'),
 S('edition','Edition statement of the copy read'),
 S('year_label','Date as shown: ranges, edition notes'),
 S('year_sort','First year of the edition read, for sorting',type='integer',**{'x-warn':{'required':True}}),
 S('place_publisher','Imprint of the copy read'),
 S('volume','Volume read'),
 S('pages','Pages of the crusade passage'),
 S('headword','Dictionary headword, for reference works'),
 S('language','Language of the text read',constraints=enum(['English','French','German','Italian','Spanish','Latin','Latin/German','Greek','Dutch'])),
 S('tradition','Country or school of transmission',**{'x-warn':enum(['Britain','France','US','Germany','Italy','Spain','Canada','Ireland','Greece','Netherlands','Belgium/Netherlands (French-derived)','Britain/US','Germany (in English)','prehistory','Wikipedia','Israel','Switzerland','Southern Netherlands','Austria'])}),
 S('genre','Genre of the work',**{'x-warn':{'required':True,**enum(GENRES)}}),
 S('census_frame','Closed frame(s) the row belongs to; blank = found outside any frame',**LIST,**{'x-itemEnum':FRAMES}),
 S('enumerates','yes = numbers the crusades; partial = one or two ordinals in passing; no = names or narrates only',constraints=enum(['yes','partial','no']),**{'x-warn':{'required':True}}),
 S('numbering_shorthand','Display text (legacy rows keep free text). Not the record: see claims.csv'),
]
for e,lab in [('H6',"Henry VI's crusade, 1195-97"),('C','1202-04, Constantinople'),('D','1217-21, Andrew II and Damietta'),('F','Frederick II, 1228-29'),('B',"Barons' crusade, 1239-41"),('L1','Louis IX, 1248-54'),('L2','Louis IX, Tunis, 1270'),('E','Edward, 1271-72')]:
    works_fields.append(S(e,f'Ordinal this edition gives {lab} in its main count. DERIVED from claims.csv by scripts/derive_from_claims.py; do not edit. Blank = no ordinal claim in the main count (see claims.csv for unnumbered, absent and other counts). Two ordinals separated by ";" when the source splits the expedition',constraints={'pattern':SLOT_PAT}))
works_fields+=[
 S('highest_ordinal','Highest ordinal the book uses for any expedition, the First to Third included (hand-coded; checked against claims.csv)',**{'x-warn':{'pattern':r'^\d+$'}}),
 S('organized_by','How the source arranges its count (free text)'),
 S('scheme_family','Scheme code; see docs/CODEBOOK.md',constraints=enum(FAMILIES)),
 S('signature_match','modern / near_modern / no against the frozen signature',**{'x-warn':enum(['modern','near_modern','no'])}),
 S('differing_slots','Signature slots that differ'),
 S('quote','Original language, under 50 words'),
 S('how_verified','Edition and place the numbers were read',constraints={'required':True}),
 S('url','Where it was read',**{'x-warn':{'pattern':r'^https?://'}}),
 S('verification_level','Strength of the reading',constraints={'required':True,**enum(VERIF)}),
 S('title_page_checked','yes = page image viewed; yes_ocr = read in the text layer; partly = imprint or title only; no',constraints=enum(['yes','yes_ocr','partly','no']),**{'x-warn':{'required':True}}),
 S('title_page_note','What was seen, or where the imprint and date come from instead'),
 S('research_pass','Which pass added or last touched the row',**LIST,**{'x-itemEnum':PASSES}),
 S('pub_country','Country of the imprint read (England, Scotland, ...; Britain when the imprint does not say which)',constraints=enum(['England','Scotland','Ireland','Wales','Britain','US','Canada'])),
 S('channel','Channel of transmission into English (Strand D)'),
 S('notes','Free text. Merged rows prefix each source note with its table, e.g. [works]'),
 S('checked_on','Date of the last read',constraints={'pattern':DATE}),
]

def res(name,path,desc,fields,pk=None,fks=(),extra=None):
    r={'name':name,'path':path,'profile':'tabular-data-resource','format':'csv','encoding':'utf-8','description':desc,'schema':{'fields':fields}}
    if pk: r['schema']['primaryKey']=pk
    if fks: r['schema']['foreignKeys']=[{'fields':f,'reference':{'resource':rr,'fields':rf}} for f,rr,rf in fks]
    if extra: r.update(extra)
    return r

R=[]
R.append(res('works','data/works.csv','Master table: one row per edition, translation or catalog read. The numbering record is claims.csv; the slot columns H6..E are derived from it.',works_fields,'work_id'))
COUNTS=r'^(main|alt\d*|reported|aside)$'
R.append(res('claims','data/claims.csv','THE NUMBERING RECORD (data model v2, 2 December 2026): one row per assertion a work makes about the numbering of the crusades, with its own evidence.',[
 S('claim_id','Stable id, never reused',constraints={'required':True,'unique':True,'pattern':r'^c\d{5}$'}),
 S('work_id','',constraints={'required':True}),
 S('count','main = the work\'s own count; alt, alt2 = a parallel count printed in the same work; reported = a count the work attributes to others; aside = an ordinal used once, outside the work\'s count',constraints={'required':True,'pattern':COUNTS}),
 S('referent_id','What the claim is about: a referent in referents.csv (the thirteen expedition codes, or an R-code for a bundle, event, unit or series; schema option 2, 12 Dec 2026). Blank when the referent is not identified (then referent_text) and for totals whose series is not recorded'),
 S('claim_type','ordinal = the expedition is the Nth; unnumbered = named in a numbered sequence without a number; included = told inside another expedition (shared_with) without a number of its own; absent = the account was read and the expedition is not there; unread = the entry for this ordinal exists but was not read; total = the work says there were N crusades; relative = an ordinal relative to a person, not to the series ("secunda eius expeditio" of Louis IX; added for Strand F, 5 Dec 2026), which does not count as numbering the crusades',constraints={'required':True,**enum(['ordinal','unnumbered','included','absent','unread','total','relative'])}),
 S('ordinal','',type='integer'),
 S('label','last = the work calls it the last crusade',constraints=enum(['last'])),
 S('shared_with','For included claims, the container. For claims on an author_defined referent, the expeditions it comprises: a check column kept for one release (validate.py compares it with referent_links.csv), then dropped. Blank otherwise',**LIST,**{'x-itemEnum':EXP}),
 S('referent_text','The referent in the coder\'s words: required when referent_id is blank (not identified, unverified), optional otherwise'),
 S('phrase','The wording as printed (short; post-1930 works a few words only)'),
 S('locator','Page, section, entry or contents line'),
 S('evidence_scope','claim = phrase and locator support this row; work = inherited from the book-level evidence in works.csv at the v2 conversion',constraints={'required':True,**enum(['claim','work'])}),
 S('verification_level','',constraints={'required':True,**enum(VERIF)}),
 S('checked_on','',constraints={'pattern':DATE}),
 S('coder','Who coded the claim; blank = not recorded (v1)'),
 S('notes','')],'claim_id',[('work_id','works','work_id'),('referent_id','referents','referent_id')]))
R.append(res('expeditions','data/expeditions.csv','Lookup table of the expeditions that works number.',[
 S('expedition_id','Code used everywhere else',constraints={'required':True,'unique':True,**enum(EXP)}),
 S('label','Plain name'),S('start','First year',type='integer'),S('end','Last year',type='integer'),
 S('leader_or_target','For disambiguation'),S('modern_number','Number in the modern one-to-eight sequence, if any',type='integer'),S('notes','Known splits and alternative counts')],'expedition_id'))
R.append(res('numberings','data/numberings.csv','DERIVED from claims.csv by scripts/derive_from_claims.py; do not edit. One row per ordinal claim of the main count that names an expedition.',[
 S('work_id','',constraints={'required':True}),S('expedition_id','',constraints={'required':True}),
 S('ordinal','',type='integer',constraints={'required':True}),S('shared_with','Other expeditions counted under the same ordinal',**LIST),
 S('source','claim_id',constraints={'pattern':r'^c\d{5}$'}),
 S('referent_id','What the claim points at: the expedition itself, or the author_defined bundle that comprises it',constraints={'required':True})],None,[('work_id','works','work_id'),('expedition_id','expeditions','expedition_id'),('source','claims','claim_id'),('referent_id','referents','referent_id')],{'x-derived':'scripts/derive_from_claims.py'}))
R.append(res('referents','data/referents.csv','What a claim can point at (schema option 2, 12 December 2026): the thirteen standard expeditions under their codes, and R-coded referents for groupings an author made, events and units with no standard code, and series known only by a total.',[
 S('referent_id','Expedition code for kind standard; R0001... otherwise. Stable, never reused',constraints={'required':True,'unique':True,'pattern':r'^(E1|E2|E3|H6|C|CH|NAV|D|F|B|L1|L2|E|R\d{4})$'}),
 S('kind','standard = one of expeditions.csv; author_defined = a grouping one author made (comprises links); event = something with no standard code (1101, the Albigensian crusade); unit = a part of one expedition (part_of link); series = the crusades behind a bare total, members unknown unless linked',constraints={'required':True,**enum(['standard','author_defined','event','unit','series'])}),
 S('label','Plain name',constraints={'required':True}),S('start','First year',type='integer'),S('end','Last year',type='integer'),
 S('theatre','Where it went or was aimed; blank for bundles (see their links)',constraints=enum(['levant','egypt','constantinople','iberia','languedoc','tunis','aegean','balkans'])),
 S('target','Against whom',constraints=enum(['muslims','christians','heretics'])),
 S('defined_in','work_id where an author_defined or series referent is defined',**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('notes','')],'referent_id'))
R.append(res('referent_links','data/referent_links.csv','Relations between referents.',[
 S('referent_id','',constraints={'required':True}),
 S('relation','comprises = made up of (a bundle and its expeditions); part_of = a piece of a larger referent; overlaps = partial overlap without containment; same_as = an author_defined referent equal to a standard one',constraints={'required':True,**enum(['comprises','part_of','overlaps','same_as'])}),
 S('other_id','',constraints={'required':True}),S('notes','')],None,[('referent_id','referents','referent_id'),('other_id','referents','referent_id')]))
R.append(res('claim_merges','data/reconciliation/claim_merges.csv','Claims retired on 12 December 2026, when each bundle of claims tied by shared_with became one claim on an author_defined referent. Resolve an old claim_id here.',[
 S('retired_claim_id','',constraints={'required':True,'unique':True,'pattern':r'^c\d{5}$'}),S('claim_id','The surviving claim',constraints={'required':True}),
 S('referent_id','',constraints={'required':True}),S('expedition_id','What the retired claim pointed at',constraints={'required':True,**enum(EXP)})],None,[('claim_id','claims','claim_id'),('referent_id','referents','referent_id')]))
R.append(res('numbering_profile','data/numbering_profile.csv','DERIVED from claims.csv by scripts/derive_from_claims.py; do not edit. The Strand D2 numbering codes for every work with claims (rules in the script header).',[
 S('work_id','',constraints={'required':True,'unique':True}),
 S('fourth_identity','Blank = not read',constraints=enum(['H6','C','both','none','other'])),
 S('fifth_identity','Blank = not read',constraints=enum(['C','D','D+F','F','none','other'])),
 S('edward_status','Blank = no claim on E',constraints=enum(['absent','named_unnumbered','inside_last','ninth_with_tunis','ninth_alone','other_number','last_unnumbered'])),
 S('ninth_referent','',constraints=enum(['tunis','tunis+edward','edward','other'])),
 S('counts','Counts present',**LIST),S('highest_main_ordinal','',type='integer'),S('stated_total','',**LIST)],'work_id',[('work_id','works','work_id')],{'x-derived':'scripts/derive_from_claims.py'}))
RELS=['cites','names','quotes','bibliography','reading_list','follows','copies','abridges','reprints','revises','same_author','same_series','parallel']
R.append(res('agents','data/agents.csv','People and organizations: authors, editors, translators, and authorities cited by name.',[
 S('agent_id','Stable slug, surname first',constraints={'required':True,'unique':True,'pattern':r'^[a-z0-9][a-z0-9\-]*$'}),
 S('name','Display name',constraints={'required':True}),S('kind','',constraints={'required':True,**enum(['person','organization'])}),
 S('wikidata','Wikidata QID; blank where no confident match (matches and evidence in data/archive/2026-12-pre-v2/wikidata_matches.csv)',constraints={'unique':True,'pattern':r'^Q\d+$'}),
 S('notes','')],'agent_id'))
R.append(res('work_agents','data/work_agents.csv','Who made each work, in what role. Replaces parsing works.author, which is kept as transcribed.',[
 S('work_id','',constraints={'required':True}),S('agent_id','',constraints={'required':True}),
 S('role','',constraints={'required':True,**enum(['author','editor','translator','reviser','continuator','compiler'])}),
 S('attribution','stated = on the title page or in the text; attributed = from a catalog, the earlier paper or inference',constraints={'required':True,**enum(['stated','attributed'])}),
 S('seq','Order on the title page',type='integer',constraints={'required':True})],None,[('work_id','works','work_id'),('agent_id','agents','agent_id')]))
R.append(res('citations','data/citations.csv','Citation and copying edges. Exactly one of cited_work_id and cited_agent_id: a work where the record says which edition, a person where it names only the author.',[
 S('citing_work_id','',constraints={'required':True}),
 S('cited_work_id','',**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('cited_agent_id','',**{'x-references':{'resource':'agents','field':'agent_id','severity':'error'}}),
 S('relation','Controlled: cites (formal citation), names (mentioned or assessed), quotes, bibliography, reading_list, follows (declares it follows or adopts), copies (shared wording, undeclared), abridges, reprints, revises, same_author, same_series, parallel (same count, copying not shown)',constraints={'required':True,**enum(RELS)}),
 S('relation_note','The relation in the recorder\'s words (all v1 wording kept here)'),
 S('evidence','Quoted or described evidence'),
 S('confidence','',constraints=enum(['documented','inferred','untested']))],None,[('citing_work_id','works','work_id')]))
R.append(res('stemma','data/stemma.csv','Textual descent between reference entries and their copies (Strand A and later). One row per parent; a row with only parent_text records an unidentified or negative finding ("unknown", "independent of Bouillet\'s text").',[
 S('child_work_id','',constraints={'required':True}),
 S('parent_work_id','',**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('parent_agent_id','',**{'x-references':{'resource':'agents','field':'agent_id','severity':'error'}}),
 S('parent_text','Part of the parent used ("frame", "opening"), or the finding when no parent is identified'),
 S('basis','',constraints=enum(['documented','inferred'])),S('evidence','')],None,[('child_work_id','works','work_id')]))
R.append(res('reasons','data/reasons/reasons.csv','Explicit statements of why a count is used, disowned, or where it came from.',[
 S('reason_id','',constraints={'required':True,'unique':True,'pattern':r'^r\d+$'}),S('year','',type='integer'),S('work',''),S('author',''),
 S('language',''),S('entry_id','work_id of the source when it has a row',**{'x-references':{'resource':'works','field':'work_id','severity':'warning'}}),
 S('kind','',constraints=enum(['statement_of_custom','correction','exclusion','inclusion_note','disclaimer','convenience','continuity','rejection','silent_inclusion','silent_exclusion','alternative_reckoning','attribution','explanation'])),
 S('target','Which count or slot'),S('expeditions_affected','Expedition codes; older rows have free text',**LIST,**{'x-warn':enum(EXP+['all'])}),S('phrase','Original wording; short for copyrighted works'),
 S('verification','',constraints=enum(VERIF)),S('source',''),S('notes','')],'reason_id'))
R.append(res('search_log','data/search_log.csv','Every search since 10 November 2026, negative results included. Linked to works only through free text in works_added.',[
 S('date','',constraints={'required':True,'pattern':DATE}),S('corpus',''),S('query',''),S('date_filter',''),
 S('hits','Free text: a number, "~50", "1,000; 80 x 6"'),S('hits_examined',''),S('works_added','Free text'),S('searcher','')]))
d2frame_status=['to_read','read','partial','not_reached','merged']
R.append(res('d2_frame','data/strand_d2/frame.csv','Strand D2 census frame: the English targets that were to be read.',[
 S('frame_id','R reference, S school, P popular, H scholarly, C church and national',constraints={'required':True,'unique':True,'pattern':r'^[RSPHC]\d{2}$'}),
 S('frame',''),S('country',''),S('genre',''),S('author',''),S('title',''),S('editions_targeted',''),
 S('existing_work_ids','',**LIST,**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('status','',constraints=enum(d2frame_status)),S('notes','')],'frame_id'))
R.append(res('d2_attributes','data/strand_d2/attributes.csv','Strand D2 fields for every English row of 1788-1945, one row per work (a 1:1 extension of works). The four numbering codes moved to numbering_profile.csv (derived) in v2.',[
 S('work_id','',constraints={'required':True,'unique':True}),
 S('frame_id','',**{'x-references':{'resource':'d2_frame','field':'frame_id','severity':'warning'}}),
 S('author_origin',''),
 S('gibbon_cited','',**LIST,**{'x-itemEnum':['none','footnote','bibliography','named_in_text','quoted','preface','unchecked']}),
 S('gibbon_edition',''),S('gibbon_numbers','Computed: all, some, none',constraints=enum(['all','some','none'])),
 S('sources_named','',**LIST),S('numbers_follow','<tradition>;<documented|inferred>',**{'x-warn':{'pattern':r'^(moreri|michaud_mills|gibbon|german|french_school|modern|own|unclear);(documented|inferred)$'}}),
 S('numbers_follow_basis','Evidence for numbers_follow, in words'),
 S('read_scope','ninth_only = read only for the ninth (fourth and fifth then blank in numbering_profile.csv)',constraints=enum(['ninth_only'])),
 S('notes',''),S('checked_on','',constraints={'pattern':DATE})],'work_id',[('work_id','works','work_id')]))
R.append(res('d2_census','data/strand_d2/census_archiveorg_titles.csv','archive.org items titled crusade(s)/crusaders 1800-1945, merged by work and condensed by hand.',[
 S('first_year','',type='integer'),S('last_year','',type='integer'),S('copies','',type='integer'),S('author',''),S('title',''),S('identifier',''),
 S('kind','',**{'x-warn':enum(['narrative','scholarship','sources','juvenile','reference','essay','other','excluded'])}),
 S('status','',constraints=enum(['read','not read','out of scope','excluded'])),
 S('work_id','',**{'x-references':{'resource':'works','field':'work_id','severity':'error'}})]))
R.append(res('d2_ninth_hits','data/strand_d2/ninth_crusade_hits_by_work.csv','Every "ninth crusade" full-text hit to 1945, grouped by work, with its referent.',[
 S('first_year','',type='integer'),S('last_year','',type='integer'),S('copies','',type='integer'),S('title',''),S('example_identifier',''),
 S('referent','',constraints=enum(['L2+E','L2','L1','E','B','G10','post-1272','other','list','metaphor','modern','mixed','unclear'])),
 S('basis','context = read around the phrase; classifier = automatic only',constraints=enum(['context','classifier'])),
 S('work_id','',**LIST,**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),S('notes','')]))
R.append(res('id_map','data/reconciliation/id_map.csv','Crosswalk from every pre-merge id to its current work_id.',[
 S('old_id','',constraints={'required':True}),S('source_table',''),S('work_id','',constraints={'required':True})],None,[('work_id','works','work_id')]))
R.append(res('conflicts','data/reconciliation/conflicts.csv','Slot disagreements found when the tables were merged, with the action taken.',[
 S('work_id',''),S('slot',''),S('winner',''),S('winner_level',''),S('winner_value',''),S('other',''),S('other_level',''),S('other_value',''),S('action','')],None,[('work_id','works','work_id')]))
R.append(res('strand_b_frame','data/strand_b/frame.csv','Strand B census frame (French works 1800-1842). work_id here is a frame id, not a works.csv id.',[
 S('work_id','Frame id (F01 ...)',constraints={'required':True,'unique':True}),S('author',''),S('title',''),S('first_year','A year, or a year with a note',**{'x-warn':{'pattern':r'^\d{4}$'}}),S('editions_in_window',''),S('genre',''),S('publisher',''),S('source_of_listing',''),
 S('status','Free text; starts with a status word',**{'x-warn':{'pattern':r'^(not_reached|coded|coded_previously|coded_task\d)\b'}})],'work_id'))

# ---------------------------------------------------------------- Strand F companion tables (5-8 December 2026)
# Vocabularies of the Strand E companion tables (protocol 4.2-4.4), with the Strand F additions (protocol 5, decision 11.5).
REGISTERS=['high_narrative','erudite','philosophical','lecture_compendium','school','chronology_table','reference','church_manual','popular',
           'papal_history','propaganda','calendar','source_edition','exam_manual','programme']
NAMING_MODES=['ordinal','ordinal+name','ordinal+date','leader_name','place','date','pope','description','passagium']
LOCI=['running_head','book_title','summary','margin','table','index','toc','narrative','note','preface']
CONFESSIONS=['catholic','protestant','none_stated','unknown']
SF='data/strand_f/'
R.append(res('strand_f_frame',SF+'frame.csv','Strand F census frame (printed numbering before Miraeus, 1450-1675, with a medieval check). Same columns as data/strand_e/frame.csv plus ranks (rank-word lead, Amendment 1.3) and catalog_ref.',[
 S('frame_id','FP papal, FT Turk, FS sources, FO orders, FK calendar, FC chronicle, FM medieval, FN start node (protocol 6, Amendment 1.2, and candidates found by the sweep)',constraints={'required':True,'unique':True,'pattern':r'^F[PTSOKCMN]\d{2,3}$'}),
 S('frame','',constraints={'required':True,**enum(['f_papal','f_turk','f_sources','f_orders','f_calendar','f_chronicle','f_medieval','start_node','strand_f_citation'])}),
 S('author',''),S('work',''),S('editions_targeted',''),S('language',''),
 S('register_provisional','Coded from title and catalog before reading',constraints=enum(REGISTERS)),
 S('where_available',''),
 S('existing_work_ids','',**LIST,**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('pair',''),
 S('status','',constraints={'required':True,**enum(['to_read','read','partial','not_reached','merged','prior_known'])}),
 S('notes',''),
 S('tier','1 = read in full; 2 = seeded sample; 3 = listed, unread',constraints={'required':True,**enum(['1','2','3'])}),
 S('read_plan','',constraints=enum(['full','sample','listed_unread','check'])),
 S('session','Planned session (protocol 10)'),
 S('ranks','Does the work rank expeditions (generalis, Haupt-, capitale, passagium generale)? Amendment 1.3',constraints={'required':True,**enum(['yes','no','unknown'])}),
 S('catalog_ref','Catalog ids: ISTC, GW, USTC, VD16, VD17, EDIT16, ESTC, BnF; ";"-separated',**LIST)],'frame_id'))
R.append(res('strand_f_chains','data/strand_f/chains.csv','Strand F citation chains (protocol 6): one row per edge, from a numbering witness to a source it names in or near its crusade passage.',[
 S('from_work','work_id of the citing witness',constraints={'required':True},**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('to_work','work_id of the cited source, when it has a row',**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('to_label','The cited source in words (always filled; the only reference when the source has no row)',constraints={'required':True}),
 S('cited_phrase','The citing wording',constraints={'required':True}),
 S('locator','Where in the citing work'),
 S('to_numbers','',constraints={'required':True,**enum(['yes','no','not_reached','open'])}),
 S('hop','1 = named by a start node',type='integer',constraints={'required':True}),
 S('stop_rule','Protocol 6 stopping rule that ends the branch, or blank if it continues',constraints=enum(['1','2','3','4'])),
 S('notes','')]))
R.append(res('strand_f_sweep_hits','data/strand_f/sweep_hits.csv','Strand F background sweep (protocol 8 and Amendment 1.3): one row per item and query family, triaged.',[
 S('corpus','',constraints={'required':True}),S('family','ordinal, date1101, date1195 or rank',constraints={'required':True,**enum(['ordinal','date1101','date1195','rank','other'])}),
 S('query',''),S('identifier','',constraints={'required':True}),S('year',''),S('author',''),S('title',''),S('snippet',''),
 S('status','untriaged until read in context',constraints={'required':True,**enum(['untriaged','coded','known','derivative','other_referent','relative','army_wave','no_crusade','misdated','not_resolved','medieval_text'])}),
 S('work_id','',**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),S('note','')]))
R.append(res('strand_f_claim_loci','data/strand_f/claim_loci.csv','Strand F claim loci (Strand E protocol 4.2). Before 1622 every ordinal claim needs image_checked = yes (Strand F protocol 5).',[
 S('claim_id','',constraints={'required':True},**{'x-references':{'resource':'claims','field':'claim_id','severity':'error'}}),
 S('locus','',constraints={'required':True,**enum(LOCI)}),S('page',''),S('image_checked','',constraints={'required':True,**enum(['yes','no'])}),S('image_url','')]))
R.append(res('strand_f_claim_attrs','data/strand_f/claim_attrs.csv','Strand F claim attributes (Strand E protocol 4.3, Strand F protocol 5).',[
 S('claim_id','',constraints={'required':True,'unique':True},**{'x-references':{'resource':'claims','field':'claim_id','severity':'error'}}),
 S('unit_term','Noun the ordinal or the name attaches to, as printed'),S('naming_mode','',constraints=enum(NAMING_MODES))],'claim_id'))
R.append(res('strand_f_work_attrs','data/strand_f/work_attrs.csv','Strand F work attributes (Strand E protocol 4.4), coded from title page and catalog before reading.',[
 S('work_id','',constraints={'required':True,'unique':True},**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('frame_id','',**{'x-references':{'resource':'strand_f_frame','field':'frame_id','severity':'error'}}),
 S('register','',constraints=enum(REGISTERS)),S('audience',''),S('confession','',constraints=enum(CONFESSIONS)),
 S('division_match','',constraints=enum(['all','some','none','n/a'])),S('loci_agree','',constraints=enum(['yes','no','partly'])),
 S('narrates_post3','',type='integer'),S('prior_known','',constraints=enum(['yes','no'])),
 S('ranks','',constraints=enum(['yes','no','unknown'])),S('notes','')],'work_id'))
R.append(res('strand_f_divisions','data/strand_f/divisions.csv','Strand F divisions beside numbered units (Strand E protocol 5).',[
 S('work_id','',constraints={'required':True}),S('seq','',type='integer',constraints={'required':True}),
 S('division_label',''),S('division_start',''),S('numbered_unit','')]))

SG='data/strand_g/'
R.append(res('strand_g_frame',SG+'frame.csv','Strand G census frame (French diffusion of the modern eight, 1823-1914). Protocol: notes/strand-g-protocol.md.',[
 S('frame_id','GX exam, GR reference, GS school, GC Catholic, GP programmes, GK scholarship',constraints={'required':True,'unique':True,'pattern':r'^G[XRSCPK]\d{2,3}$'}),
 S('frame','',constraints={'required':True,**enum(['g_exam','g_ref','g_school','g_prog','g_scholar','g_catholic'])}),
 S('author',''),S('work',''),S('editions_targeted',''),S('language',''),
 S('register_provisional','',constraints=enum(REGISTERS)),S('where_available',''),
 S('existing_work_ids','',**LIST,**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('status','',constraints={'required':True,**enum(['to_read','read','partial','not_reached','merged','prior_known'])}),
 S('notes',''),S('tier','',constraints={'required':True,**enum(['1','2','3'])}),S('read_plan','',constraints=enum(['full','sample','listed_unread','check']))],'frame_id'))
R.append(res('strand_g_work_attrs',SG+'work_attrs.csv','Strand G work attributes, coded from title page and imprint before the crusade passage is read.',[
 S('work_id','',constraints={'required':True,'unique':True},**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('frame_id','',**{'x-references':{'resource':'strand_g_frame','field':'frame_id','severity':'error'}}),
 S('register','',constraints=enum(REGISTERS)),S('audience',''),S('confession','',constraints=enum(CONFESSIONS)),
 S('publisher',''),S('series',''),S('notes','')],'work_id'))

SH='data/strand_h/'
R.append(res('strand_h_frame',SH+'frame.csv','Strand H census frame (German diffusion and the Frederick-fifth seven, 1780-1914). Protocol: notes/strand-h-protocol.md.',[
 S('frame_id','HR reference, HS school, HC church history, HK scholarship, HT translations',constraints={'required':True,'unique':True,'pattern':r'^H[RSCKT]\d{2,3}$'}),
 S('frame','',constraints={'required':True,**enum(['h_ref','h_school','h_church','h_scholar','h_transl'])}),
 S('author',''),S('work',''),S('editions_targeted',''),S('language',''),
 S('register_provisional','',constraints=enum(REGISTERS)),S('where_available',''),
 S('existing_work_ids','',**LIST,**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('status','',constraints={'required':True,**enum(['to_read','read','partial','not_reached','merged','prior_known'])}),
 S('notes',''),S('tier','',constraints={'required':True,**enum(['1','2','3'])}),S('read_plan','',constraints=enum(['full','sample','listed_unread','check']))],'frame_id'))
R.append(res('strand_h_work_attrs',SH+'work_attrs.csv','Strand H work attributes, coded from title, imprint and catalog record before the crusade passage is read.',[
 S('work_id','',constraints={'required':True,'unique':True},**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('frame_id','',**{'x-references':{'resource':'strand_h_frame','field':'frame_id','severity':'error'}}),
 S('register','',constraints=enum(REGISTERS)),S('audience',''),S('confession','',constraints=enum(CONFESSIONS)),
 S('publisher',''),S('series',''),S('notes','')],'work_id'))

SI='data/strand_i/'
R.append(res('strand_i_frame',SI+'frame.csv','Strand I census frame (Italian diffusion, 1800-1914). Protocol: notes/strand-i-protocol.md.',[
 S('frame_id','IR reference, IS school, IC church history, IK scholarship and Cantù, IT translations',constraints={'required':True,'unique':True,'pattern':r'^I[RSCKT]\d{2,3}$'}),
 S('frame','',constraints={'required':True,**enum(['i_ref','i_school','i_church','i_scholar','i_transl'])}),
 S('author',''),S('work',''),S('editions_targeted',''),S('language',''),
 S('register_provisional','',constraints=enum(REGISTERS)),S('where_available',''),
 S('existing_work_ids','',**LIST,**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('status','',constraints={'required':True,**enum(['to_read','read','partial','not_reached','merged','prior_known'])}),
 S('notes',''),S('tier','',constraints={'required':True,**enum(['1','2','3'])}),S('read_plan','',constraints=enum(['full','sample','listed_unread','check']))],'frame_id'))
R.append(res('strand_i_work_attrs',SI+'work_attrs.csv','Strand I work attributes, coded from title, imprint and catalog record before the crusade passage is read.',[
 S('work_id','',constraints={'required':True,'unique':True},**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('frame_id','',**{'x-references':{'resource':'strand_i_frame','field':'frame_id','severity':'error'}}),
 S('register','',constraints=enum(REGISTERS)),S('audience',''),S('confession','',constraints=enum(CONFESSIONS)),
 S('publisher',''),S('series',''),S('notes','')],'work_id'))

SJ='data/strand_j/'
R.append(res('strand_j_frame',SJ+'frame.csv','Strand J census frame (numbering 1905-1965, English, French, German, Italian; others noted). Protocol: notes/strand-j-protocol.md.',[
 S('frame_id','JR reference, JS school, JC church history, JK scholarship, JT translations',constraints={'required':True,'unique':True,'pattern':r'^J[RSCKT]\d{2,3}$'}),
 S('frame','',constraints={'required':True,**enum(['j_ref','j_school','j_church','j_scholar','j_transl'])}),
 S('author',''),S('work',''),S('editions_targeted',''),S('language',''),
 S('register_provisional','',constraints=enum(REGISTERS)),S('where_available',''),
 S('existing_work_ids','',**LIST,**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('status','',constraints={'required':True,**enum(['to_read','read','partial','not_reached','merged','prior_known'])}),
 S('notes',''),S('tier','',constraints={'required':True,**enum(['1','2','3'])}),S('read_plan','',constraints=enum(['full','sample','listed_unread','check']))],'frame_id'))
R.append(res('strand_j_work_attrs',SJ+'work_attrs.csv','Strand J work attributes, coded from title, imprint and catalog record before the crusade passage is read.',[
 S('work_id','',constraints={'required':True,'unique':True},**{'x-references':{'resource':'works','field':'work_id','severity':'error'}}),
 S('frame_id','',**{'x-references':{'resource':'strand_j_frame','field':'frame_id','severity':'error'}}),
 S('register','',constraints=enum(REGISTERS)),S('audience',''),S('confession','',constraints=enum(CONFESSIONS)),
 S('publisher',''),S('series',''),S('notes','')],'work_id'))

dp={'name':'who-numbered-the-crusades','title':'Who Numbered the Crusades? Print dataset','version':'0.9.0',
 'description':'How works from the twelfth century to the present number the crusades. Core tables, Strand D2 tables and reconciliation tables. Derived analysis tables (data/strand_d2/*_pivot etc., data/usage/), the ledger and the Wikipedia tables are not yet described here; see data/README.md. Validate with: python3 scripts/validate.py',
 'licenses':[{'name':'CC-BY-4.0','path':'https://creativecommons.org/licenses/by/4.0/'}],
 'contributors':[{'title':'John Giebfried','role':'author'}],
 'x-conventions':{'list':'type "list" with delimiter ";" = several values in one cell','x-warn':'rules the data should meet but does not yet; scripts/validate.py reports them as warnings','x-references':'foreign keys on list fields or with warning severity, checked by scripts/validate.py','x-itemEnum':'allowed values for each item of a list field'},
 'resources':R}
json.dump(dp, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','datapackage.json'),'w'), indent=1, ensure_ascii=False)
print(len(R),'resources')
