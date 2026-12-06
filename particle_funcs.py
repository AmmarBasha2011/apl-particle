"""مولّد تلقائياً — مكتبة particle لـ APL.

مكتبة particle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية particle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARTICLE_FUNCS = {
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل": "particle.particle.particle.Particle",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_إلى_قائمة": "particle.particle.particle.Particle.to_list",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_إلى_قاموس": "particle.particle.particle.Particle.to_dict",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_تابل_لوديد": "particle.particle.particle.Particle.table_loaded",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_تابل_ناميس": "particle.particle.particle.Particle.table_names",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_حمّل_تابل": "particle.particle.particle.Particle.load_table",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_ديسكريب": "particle.particle.particle.Particle.describe",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_فروم_اسم": "particle.particle.particle.Particle.from_name",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_فروم_بدجيد": "particle.particle.particle.Particle.from_pdgid",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_فروم_نوكليوس_معلومات": "particle.particle.particle.Particle.from_nucleus_info",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_فروم_يفتجين_اسم": "particle.particle.particle.Particle.from_evtgen_name",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_فيندال": "particle.particle.particle.Particle.findall",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_فينديتير": "particle.particle.particle.Particle.finditer",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_كل": "particle.particle.particle.Particle.all",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_نوت_فاوند": "particle.particle.particle.ParticleNotFound",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_يمبتي": "particle.particle.particle.Particle.empty",
    "بارتيكل_بارتيكل_بارتيكل_بارتيكل_ينفيرت": "particle.particle.particle.Particle.invert",
    "بارتيكل_بارتيكل_بارتيكل_ينفاليد_بارتيكل": "particle.particle.particle.InvalidParticle",
    "بارتيكل_بارتيكل_كونفيرت_برودوك_فيليس": "particle.particle.convert.produce_files",
    "بارتيكل_بارتيكل_كونفيرت_جلب_فروم_بدج_تكست": "particle.particle.convert.get_from_pdg_txt",
    "بارتيكل_بارتيكل_كونفيرت_جلب_فروم_بدج_يكستينديد": "particle.particle.convert.get_from_pdg_extended",
    "بارتيكل_بارتيكل_كونفيرت_جلب_فروم_لاتيكس": "particle.particle.convert.get_from_latex",
    "بارتيكل_بارتيكل_كونفيرت_حدّث_فروم_تكست": "particle.particle.convert.update_from_txt",
    "بارتيكل_بارتيكل_كونفيرت_رتّب_بارتيكليس": "particle.particle.convert.sort_particles",
    "بارتيكل_بارتيكل_كونفيرت_شغّل_ريجين": "particle.particle.convert.run_regen",
    "بارتيكل_بارتيكل_كونفيرت_شغّل_كونفيرت": "particle.particle.convert.run_convert",
    "بارتيكل_بارتيكل_كونفيرت_صفّي_ملف": "particle.particle.convert.filter_file",
    "بارتيكل_بارتيكل_كونفيرت_فيرسيون_هيدير": "particle.particle.convert.version_header",
    "بارتيكل_بارتيكل_كونفيرت_كونفيرت": "particle.particle.convert.convert",
    "بارتيكل_بارتيكل_كونفيرت_مين": "particle.particle.convert.main",
    "بارتيكل_بارتيكل_كينيماتيكس_ليفيتيم_إلى_ويدث": "particle.particle.kinematics.lifetime_to_width",
    "بارتيكل_بارتيكل_كينيماتيكس_ويدث_إلى_ليفيتيم": "particle.particle.kinematics.width_to_lifetime",
    "بارتيكل_بارتيكل_وتيليتيس_بروجراماتيك_اسم": "particle.particle.utilities.programmatic_name",
    "بارتيكل_بارتيكل_وتيليتيس_جريك_ليتير_اسم_إلى_ونيكود": "particle.particle.utilities.greek_letter_name_to_unicode",
    "بارتيكل_بارتيكل_وتيليتيس_لاتيكس_إلى_هتمل_اسم": "particle.particle.utilities.latex_to_html_name",
    "بارتيكل_بارتيكل_وتيليتيس_لاتيكس_اسم_ونيكود": "particle.particle.utilities.latex_name_unicode",
    "بارتيكل_بارتيكل_وتيليتيس_نص_ويث_ونك": "particle.particle.utilities.str_with_unc",
    "بارتيكل_بارتيكل_ينومس_باريتي": "particle.particle.enums.Parity",
    "بارتيكل_بارتيكل_ينومس_تشارج": "particle.particle.enums.Charge",
    "بارتيكل_بارتيكل_ينومس_سبين_نوع": "particle.particle.enums.SpinType",
    "بارتيكل_بارتيكل_ينومس_ستاتوس": "particle.particle.enums.Status",
    "بارتيكل_بارتيكل_ينومس_ينف": "particle.particle.enums.Inv",
    "بارتيكل_بدجيد_بدجيد_PDGID": "particle.pdgid.pdgid.PDGID",
    "بارتيكل_بدجيد_بدجيد_PDGID_معلومات": "particle.pdgid.pdgid.PDGID.info",
    "بارتيكل_بدجيد_فونكتيونس_A": "particle.pdgid.functions.A",
    "بارتيكل_بدجيد_فونكتيونس_J": "particle.pdgid.functions.J",
    "بارتيكل_بدجيد_فونكتيونس_L": "particle.pdgid.functions.L",
    "بارتيكل_بدجيد_فونكتيونس_S": "particle.pdgid.functions.S",
    "بارتيكل_بدجيد_فونكتيونس_Z": "particle.pdgid.functions.Z",
    "بارتيكل_بدجيد_فونكتيونس_ابسبيد": "particle.pdgid.functions.abspid",
    "بارتيكل_بدجيد_فونكتيونس_تشارج": "particle.pdgid.functions.charge",
    "بارتيكل_بدجيد_فونكتيونس_ثري_تشارج": "particle.pdgid.functions.three_charge",
    "بارتيكل_بدجيد_فونكتيونس_ج_سبين": "particle.pdgid.functions.j_spin",
    "بارتيكل_بدجيد_فونكتيونس_س_سبين": "particle.pdgid.functions.s_spin",
    "بارتيكل_بدجيد_فونكتيونس_ل_سبين": "particle.pdgid.functions.l_spin",
    "بارتيكل_بدجيد_فونكتيونس_لوكاتيون": "particle.pdgid.functions.Location",
    "بارتيكل_بدجيد_فونكتيونس_هل_SUSY": "particle.pdgid.functions.is_SUSY",
    "بارتيكل_بدجيد_فونكتيونس_هل_باريون": "particle.pdgid.functions.is_baryon",
    "بارتيكل_بدجيد_فونكتيونس_هل_بينتاكوارك": "particle.pdgid.functions.is_pentaquark",
    "بارتيكل_بدجيد_فونكتيونس_هل_تيتراكوارك": "particle.pdgid.functions.is_tetraquark",
    "بارتيكل_بدجيد_فونكتيونس_هل_تيتشنيكولور": "particle.pdgid.functions.is_technicolor",
    "بارتيكل_بدجيد_فونكتيونس_هل_جاوج_بوسون_ور_هيجس": "particle.pdgid.functions.is_gauge_boson_or_higgs",
    "بارتيكل_بدجيد_فونكتيونس_هل_جينيراتور_سبيسيفيك": "particle.pdgid.functions.is_generator_specific",
    "بارتيكل_بدجيد_فونكتيونس_هل_ديكوارك": "particle.pdgid.functions.is_diquark",
    "بارتيكل_بدجيد_فونكتيونس_هل_ديون": "particle.pdgid.functions.is_dyon",
    "بارتيكل_بدجيد_فونكتيونس_هل_رهادرون": "particle.pdgid.functions.is_Rhadron",
    "بارتيكل_بدجيد_فونكتيونس_هل_سبيسيال_بارتيكل": "particle.pdgid.functions.is_special_particle",
    "بارتيكل_بدجيد_فونكتيونس_هل_سكوارك": "particle.pdgid.functions.is_squark",
    "بارتيكل_بدجيد_فونكتيونس_هل_سليبتون": "particle.pdgid.functions.is_slepton",
    "بارتيكل_بدجيد_فونكتيونس_هل_سم_جاوج_بوسون_ور_هيجس": "particle.pdgid.functions.is_sm_gauge_boson_or_higgs",
    "بارتيكل_بدجيد_فونكتيونس_هل_سم_كوارك": "particle.pdgid.functions.is_sm_quark",
    "بارتيكل_بدجيد_فونكتيونس_هل_سم_ليبتون": "particle.pdgid.functions.is_sm_lepton",
    "بارتيكل_بدجيد_فونكتيونس_هل_فاليد": "particle.pdgid.functions.is_valid",
    "بارتيكل_بدجيد_فونكتيونس_هل_قبال": "particle.pdgid.functions.is_Qball",
    "بارتيكل_بدجيد_فونكتيونس_هل_كوارك": "particle.pdgid.functions.is_quark",
    "بارتيكل_بدجيد_فونكتيونس_هل_ليبتون": "particle.pdgid.functions.is_lepton",
    "بارتيكل_بدجيد_فونكتيونس_هل_ميسون": "particle.pdgid.functions.is_meson",
    "بارتيكل_بدجيد_فونكتيونس_هل_نوكليوس": "particle.pdgid.functions.is_nucleus",
    "بارتيكل_بدجيد_فونكتيونس_هل_هادرون": "particle.pdgid.functions.is_hadron",
    "بارتيكل_بدجيد_فونكتيونس_هل_يكسيتيد_كوارك_ور_ليبتون": "particle.pdgid.functions.is_excited_quark_or_lepton",
    "بارتيكل_بدجيد_فونكتيونس_يملك_بوتوم": "particle.pdgid.functions.has_bottom",
    "بارتيكل_بدجيد_فونكتيونس_يملك_تشارم": "particle.pdgid.functions.has_charm",
    "بارتيكل_بدجيد_فونكتيونس_يملك_توب": "particle.pdgid.functions.has_top",
    "بارتيكل_بدجيد_فونكتيونس_يملك_دون": "particle.pdgid.functions.has_down",
    "بارتيكل_بدجيد_فونكتيونس_يملك_سترانج": "particle.pdgid.functions.has_strange",
    "بارتيكل_بدجيد_فونكتيونس_يملك_فوندامينتال_انتي": "particle.pdgid.functions.has_fundamental_anti",
    "بارتيكل_بدجيد_فونكتيونس_يملك_وب": "particle.pdgid.functions.has_up",
    "بارتيكل_بيثيا_بيثيد_بيثيا_ID": "particle.pythia.pythiaid.PythiaID",
    "بارتيكل_بيثيا_بيثيد_بيثيا_ID_إلى_بدجيد": "particle.pythia.pythiaid.PythiaID.to_pdgid",
    "بارتيكل_بيثيا_بيثيد_بيثيا_ID_فروم_بدجيد": "particle.pythia.pythiaid.PythiaID.from_pdgid",
    "بارتيكل_تيبينج_يملك_افتح": "particle.typing.HasOpen",
    "بارتيكل_تيبينج_يملك_افتح_افتح": "particle.typing.HasOpen.open",
    "بارتيكل_تيبينج_يملك_اقرأ": "particle.typing.HasRead",
    "بارتيكل_تيبينج_يملك_اقرأ_اقرأ": "particle.typing.HasRead.read",
    "بارتيكل_جينت_جينت_3_يد_جينت_3_ID": "particle.geant.geant3id.Geant3ID",
    "بارتيكل_كورسيكا_كورسيكا_7_يد_كورسيكا_7_ID": "particle.corsika.corsika7id.Corsika7ID",
    "بارتيكل_كورسيكا_كورسيكا_7_يد_كورسيكا_7_ID_إلى_بدجيد": "particle.corsika.corsika7id.Corsika7ID.to_pdgid",
    "بارتيكل_كورسيكا_كورسيكا_7_يد_كورسيكا_7_ID_اسم": "particle.corsika.corsika7id.Corsika7ID.name",
    "بارتيكل_كورسيكا_كورسيكا_7_يد_كورسيكا_7_ID_فروم_بارتيكل_ديسكريبتيون": "particle.corsika.corsika7id.Corsika7ID.from_particle_description",
    "بارتيكل_كورسيكا_كورسيكا_7_يد_كورسيكا_7_ID_هل_بارتيكل": "particle.corsika.corsika7id.Corsika7ID.is_particle",
    "بارتيكل_كونفيرتيرس_بيماب_بي_طبّق": "particle.converters.bimap.BiMap",
    "بارتيكل_كونفيرتيرس_بيماب_ديريكتيونال_طبّق": "particle.converters.bimap.DirectionalMap",
    "بارتيكل_كونفيرتيرس_بيماب_ديريكتيونال_مابس": "particle.converters.bimap.DirectionalMaps",
    "بارتيكل_لهكب_فونكتيونس_إلى_لهكب_اسم": "particle.lhcb.functions.to_lhcb_name",
    "بارتيكل_لهكب_فونكتيونس_فروم_لهكب_اسم": "particle.lhcb.functions.from_lhcb_name",
    "بارتيكل_مسيد_MC_بارتيكل_ID": "particle.mcid.MCParticleID",
    "بارتيكل_مسيد_MC_بارتيكل_ID_إلى_بدجيد": "particle.mcid.MCParticleID.to_pdgid",
    "بارتيكل_مسيد_MC_بارتيكل_ID_فروم_بدجيد": "particle.mcid.MCParticleID.from_pdgid",
    "بارتيكل_يكسيبتيونس_ماتشينج_ID_نوت_فاوند": "particle.exceptions.MatchingIDNotFound",
}

PARTICLE_CONSTS = {
    "بارتيكل_بارتيكل_كونفيرت_FILE_DIR": "particle.particle.convert.FILE_DIR",
    "بارتيكل_بدجيد_فونكتيونس_لوكاتيون_N": "particle.pdgid.functions.Location.N",
    "بارتيكل_بدجيد_فونكتيونس_لوكاتيون_N10": "particle.pdgid.functions.Location.N10",
    "بارتيكل_بدجيد_فونكتيونس_لوكاتيون_N8": "particle.pdgid.functions.Location.N8",
    "بارتيكل_بدجيد_فونكتيونس_لوكاتيون_N9": "particle.pdgid.functions.Location.N9",
    "بارتيكل_كونفيرتيرس_TYPE_تشيكينج": "particle.converters.TYPE_CHECKING",
}

IMPORT_MODULES = ['particle', 'particle.converters', 'particle.converters.bimap', 'particle.corsika.corsika7id', 'particle.exceptions', 'particle.geant.geant3id', 'particle.lhcb.functions', 'particle.mcid', 'particle.particle.convert', 'particle.particle.enums', 'particle.particle.kinematics', 'particle.particle.particle', 'particle.particle.utilities', 'particle.pdgid.functions', 'particle.pdgid.pdgid', 'particle.pythia.pythiaid', 'particle.typing']
IMPORT_CHECK = r"(?<![\w.])(?:particle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARTICLE_HELP = [
    "# particle - مكتبة particle للغة APL",
]

_PARTICLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _particle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARTICLE_CONSTS:
        return PARTICLE_CONSTS[word]
    if word in PARTICLE_FUNCS:
        return PARTICLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARTICLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARTICLE_TOKEN.sub(_particle_replace, text)
