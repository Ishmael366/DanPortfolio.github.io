export const entries=[
{id:'sparkles',symbol:'✨',name:'Sparkles',category:'Celebration',meaning:'Adds a sense of something fresh, special or polished; often marks an exciting new detail.'},
{id:'party',symbol:'🎉',name:'Party popper',category:'Celebration',meaning:'Celebrates a birthday, successful launch, milestone or piece of good news.'},
{id:'heart',symbol:'❤️',name:'Red heart',category:'Connection',meaning:'Expresses affection, care or appreciation, with the relationship providing context.'},
{id:'hands',symbol:'🙌',name:'Raised hands',category:'Celebration',meaning:'Shows shared excitement, praise or a feeling of having reached a goal.'},
{id:'wave',symbol:'👋',name:'Waving hand',category:'Connection',meaning:'A friendly hello or goodbye, or a gentle way to introduce yourself.'},
{id:'handshake',symbol:'🤝',name:'Handshake',category:'Connection',meaning:'Signals cooperation, an agreement or appreciation for working together.'},
{id:'seedling',symbol:'🌱',name:'Seedling',category:'Nature',meaning:'Suggests new growth, a beginning or steady progress on a developing idea.'},
{id:'sun',symbol:'☀️',name:'Sun',category:'Nature',meaning:'Describes bright weather or adds a warm, optimistic mood to a message.'},
{id:'moon',symbol:'🌙',name:'Crescent moon',category:'Nature',meaning:'Sets an evening atmosphere or offers a quiet good-night sentiment.'},
{id:'thinking',symbol:'🤔',name:'Thinking face',category:'Expression',meaning:'Shows consideration or uncertainty; it may also playfully question an idea.'},
{id:'relief',symbol:'😌',name:'Relieved face',category:'Expression',meaning:'Expresses calm, contentment or the relief that follows a stressful moment.'},
{id:'laugh',symbol:'😂',name:'Face with tears of joy',category:'Expression',meaning:'Communicates strong amusement, though tone can vary between generations and groups.'}];
export function search(query='',category='All'){const q=query.trim().toLocaleLowerCase();return entries.filter(x=>(category==='All'||x.category===category)&&(x.name+' '+x.meaning+' '+x.category).toLocaleLowerCase().includes(q))}
