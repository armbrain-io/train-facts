import csv,os,datetime
W='/home/claude/work/'
ev=[];fa=[];rp=[];pi=[];wn=[];ld=[]
C='https://csa-railroads.com/Essays/Orignial%20Docs/NP/RD/NP,%20RD%20'
WV='https://archive.wvculture.org/History/sesquicentennial/'
H="event_date,date_precision,place,country,latitude,longitude,railroad,event_type,people_named,killed,injured,money,first_reported,how_it_ended,summary".split(',')
def R(n,src,typ,q=None,alt=None,extra=(),reports=(),notes=None,**f):
    id='10-%03d'%n; q=q or {}; alt=alt or {}
    f.setdefault('country','United States'); f.setdefault('date_precision','day')
    ev.append([id]+[f.get(h,'') for h in H])
    yr=f['event_date'][:4]
    for h in H:
        if h in('date_precision','event_type','summary') or not f.get(h):continue
        l,t=alt.get(h,(src,typ))
        fa.append([id,h,f[h],{'killed':'people','injured':'people','latitude':'degrees','longitude':'degrees','money':'US or Confederate dollars as printed'}.get(h,''),yr,l,t,q.get(h,''),''])
    for (field,val,unit,l,t,qq) in extra: fa.append([id,field,val,unit,yr,l,t,qq,''])
    for (paper,city,d,page,head,l,qq,view) in reports:
        rp.append(['10-R%03d'%(len(rp)+1),id,paper,city,d,page,head,l,qq,'',view,'public domain'])
    k,later,words,heads,tone,link,conf=notes
    wn.append([id,k,later,words,'; '.join(h+' (new)' for h in heads),tone,link,conf])
def P(id,view,yr,desc,pl,il,lic,rh,cl,use,col):
    pi.append(['10-P%03d'%(len(pi)+1),'10-%03d'%id,view,yr,desc,pl,il,lic,rh,cl,use,col])
def save(status='working',removed=0):
    def w(n,h,r):
        with open(W+n+'.tmp','w',newline='',encoding='utf-8') as x:
            c=csv.writer(x);c.writerow(h.split(','));c.writerows(r)
        os.replace(W+n+'.tmp',W+n)
    w('batch-10.csv','id,'+','.join(H),ev)
    w('batch-10-facts.csv','id,field,value,unit,year,source_link,source_type,exact_quote,english_translation',fa)
    w('batch-10-reports.csv','report_id,id,paper,city,print_date,page,headline_as_printed,page_link,exact_quote,english_translation,view_of_the_paper,text_status',rp)
    w('batch-10-pictures.csv','picture_id,id,view,year_taken,description,page_link,image_link,license,rights_holder,credit_line,use_status,color',pi)
    w('batch-10-writing-notes.csv','id,what_was_known_that_day,what_came_out_later,period_words,headline_ideas,tone,player_link,confidence',wn)
    w('leads-10.csv','link,place,what it may hold,why it matters',ld)
    w('progress/batch-10.csv','status,last_updated,records_kept,records_removed',[[status,datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),len(ev),removed]])
    print(len(ev),len(fa),len(rp),len(pi))
