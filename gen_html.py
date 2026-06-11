html = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>简历优化助手</title>
  <style>
    :root {
      --blue:#1E40AF;--blue-light:#3B82F6;--blue-bg:#EFF6FF;
      --sidebar-bg:#0F172A;--sidebar-hover:#1E293B;--sidebar-active:#1D4ED8;
      --bg:#F1F5F9;--card:#FFFFFF;--border:#E2E8F0;--text:#1E293B;--muted:#64748B;
      --green:#059669;--green-bg:#ECFDF5;--red:#DC2626;--red-bg:#FEF2F2;
      --radius:10px;--shadow:0 1px 3px rgba(0,0,0,0.07),0 4px 16px rgba(0,0,0,0.05);--t:0.22s ease;
    }
    *,*::before,*::after{box-sizing:border-box;margin:0;padding:0;}
    body{font-family:"微软雅黑","PingFang SC",system-ui,sans-serif;background:var(--bg);color:var(--text);height:100vh;display:flex;flex-direction:column;overflow:hidden;}
    .app-header{background:linear-gradient(135deg,#1E3A5F 0%,#1E40AF 100%);color:white;padding:0 20px;height:54px;display:flex;align-items:center;gap:14px;flex-shrink:0;box-shadow:0 2px 10px rgba(0,0,0,0.25);z-index:100;}
    .btn-hist{display:flex;align-items:center;gap:6px;background:rgba(255,255,255,0.12);border:1px solid rgba(255,255,255,0.2);color:white;padding:6px 13px;border-radius:6px;cursor:pointer;font-size:13px;font-family:inherit;font-weight:500;transition:background var(--t);}
    .btn-hist:hover{background:rgba(255,255,255,0.2);}.btn-hist.on{background:rgba(255,255,255,0.25);}
    .hbadge{background:rgba(255,255,255,0.25);border-radius:10px;padding:1px 7px;font-size:11px;margin-left:2px;}
    .header-title{font-size:18px;font-weight:700;letter-spacing:-0.3px;}.header-sub{font-size:12px;opacity:0.65;margin-left:6px;}
    .app-body{display:flex;flex:1;overflow:hidden;}
    .hist-sidebar{width:0;overflow:hidden;background:var(--sidebar-bg);flex-shrink:0;transition:width var(--t);display:flex;flex-direction:column;}
    .hist-sidebar.open{width:256px;}
    .hist-head{padding:14px 16px 10px;color:#475569;font-size:11px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;border-bottom:1px solid #1E293B;flex-shrink:0;}
    .hist-list{flex:1;overflow-y:auto;padding:6px;}
    .hist-list::-webkit-scrollbar{width:4px;}.hist-list::-webkit-scrollbar-thumb{background:#334155;border-radius:2px;}
    .hist-empty{color:#475569;font-size:12px;text-align:center;padding:28px 12px;line-height:1.7;}
    .hist-item{padding:9px 11px;border-radius:7px;cursor:pointer;transition:background var(--t);margin-bottom:2px;}
    .hist-item:hover{background:var(--sidebar-hover);}.hist-item.active{background:var(--sidebar-active);}
    .hist-title{color:#CBD5E1;font-size:12.5px;font-weight:500;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
    .hist-item.active .hist-title{color:white;}
    .hist-time{color:#475569;font-size:11px;margin-top:2px;}.hist-item.active .hist-time{color:#93C5FD;}
    .main{flex:1;display:flex;overflow:hidden;}
    .input-panel{width:375px;flex-shrink:0;overflow-y:auto;padding:18px 14px 18px 18px;display:flex;flex-direction:column;gap:14px;}
    .input-panel::-webkit-scrollbar{width:4px;}.input-panel::-webkit-scrollbar-thumb{background:#CBD5E1;border-radius:2px;}
    .preview-panel{flex:1;display:flex;flex-direction:column;overflow:hidden;padding:18px 18px 18px 4px;}
    .card{background:var(--card);border-radius:var(--radius);box-shadow:var(--shadow);border:1px solid var(--border);}
    .card-head{padding:13px 16px 0;display:flex;align-items:center;gap:8px;}
    .card-step{width:20px;height:20px;background:var(--blue);color:white;border-radius:50%;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;}
    .card-title{font-size:13px;font-weight:600;color:var(--blue);}
    .card-body{padding:11px 16px 15px;}
    .resume-ind{display:flex;align-items:center;gap:6px;font-size:12px;padding:6px 10px;border-radius:6px;margin-bottom:10px;}
    .resume-ind.ok{background:var(--green-bg);color:var(--green);}.resume-ind.none{background:#FFF7ED;color:#B45309;}
    .upload-zone{border:2px dashed #CBD5E1;border-radius:8px;padding:16px 12px;text-align:center;cursor:pointer;transition:border-color var(--t),background var(--t);position:relative;}
    .upload-zone:hover,.upload-zone.drag-over{border-color:var(--blue-light);background:var(--blue-bg);}
    .upload-zone input{position:absolute;inset:0;opacity:0;cursor:pointer;width:100%;}
    .upload-icon{font-size:26px;margin-bottom:5px;}.upload-hint{font-size:12px;color:var(--muted);line-height:1.5;}.upload-hint strong{color:var(--blue);}
    .upload-fb{margin-top:8px;font-size:12px;padding:8px 11px;border-radius:6px;display:none;white-space:pre-wrap;word-break:break-all;}
    .upload-fb.ok{background:var(--green-bg);color:var(--green);display:block;}.upload-fb.err{background:var(--red-bg);color:var(--red);display:block;}
    .tab-bar{display:flex;gap:2px;background:#F1F5F9;border-radius:8px;padding:3px;margin-bottom:11px;}
    .tab-btn{flex:1;padding:6px;border:none;background:transparent;border-radius:6px;font-size:12px;font-family:inherit;color:var(--muted);cursor:pointer;font-weight:500;transition:background var(--t),color var(--t);}
    .tab-btn:hover{color:var(--text);}.tab-btn.on{background:white;color:var(--blue);font-weight:600;box-shadow:0 1px 3px rgba(0,0,0,0.1);}
    .tab-pane{display:none;}.tab-pane.on{display:block;}
    textarea{width:100%;border:1px solid var(--border);border-radius:8px;padding:10px 11px;font-size:13px;font-family:inherit;resize:vertical;min-height:130px;outline:none;transition:border-color var(--t);line-height:1.6;color:var(--text);background:white;}
    textarea:focus{border-color:var(--blue-light);}
    .img-zone{border:2px dashed #CBD5E1;border-radius:8px;padding:20px 12px;text-align:center;cursor:pointer;transition:border-color var(--t),background var(--t);position:relative;}
    .img-zone:hover,.img-zone.drag-over{border-color:var(--blue-light);background:var(--blue-bg);}
    .img-zone input{position:absolute;inset:0;opacity:0;cursor:pointer;width:100%;}
    .img-thumb{display:none;margin-bottom:10px;}.img-thumb.show{display:block;}
    .img-thumb img{max-width:100%;max-height:110px;border-radius:6px;object-fit:contain;background:#F8FAFC;}
    .url-row{display:flex;gap:8px;margin-bottom:10px;}
    .url-row input{flex:1;border:1px solid var(--border);border-radius:8px;padding:8px 11px;font-size:13px;font-family:inherit;outline:none;transition:border-color var(--t);color:var(--text);}
    .url-row input:focus{border-color:var(--blue-light);}
    .btn-fetch{padding:8px 13px;background:var(--blue);color:white;border:none;border-radius:8px;font-size:12px;font-family:inherit;font-weight:600;cursor:pointer;transition:background var(--t);white-space:nowrap;}
    .btn-fetch:hover{background:#1D4ED8;}.btn-fetch:disabled{opacity:0.6;cursor:not-allowed;}
    .ext-label{font-size:11px;color:var(--muted);margin-bottom:5px;font-weight:500;}
    .inline-load{display:none;align-items:center;gap:8px;color:var(--muted);font-size:12px;padding:8px 0;}
    .inline-load.show{display:flex;}
    .dots span{display:inline-block;width:5px;height:5px;border-radius:50%;background:var(--blue-light);animation:dp 1.2s ease-in-out infinite;}
    .dots span:nth-child(2){animation-delay:0.2s;}.dots span:nth-child(3){animation-delay:0.4s;}
    @keyframes dp{0%,80%,100%{transform:scale(0.6);opacity:.4}40%{transform:scale(1);opacity:1}}
    .err-msg{display:none;background:var(--red-bg);color:var(--red);padding:7px 11px;border-radius:6px;font-size:12px;margin-top:8px;}
    .btn-optimize{width:100%;padding:13px;background:linear-gradient(135deg,#1E40AF,#3B82F6);color:white;border:none;border-radius:var(--radius);font-size:15px;font-weight:700;font-family:inherit;cursor:pointer;transition:opacity var(--t),transform var(--t);box-shadow:0 4px 14px rgba(30,64,175,0.4);letter-spacing:0.4px;}
    .btn-optimize:hover{opacity:0.9;transform:translateY(-1px);}.btn-optimize:active{transform:translateY(0);}.btn-optimize:disabled{opacity:0.6;cursor:not-allowed;transform:none;}
    .preview-card{flex:1;display:flex;flex-direction:column;overflow:hidden;}
    .pv-toolbar{padding:11px 16px;display:flex;align-items:center;gap:10px;border-bottom:1px solid var(--border);flex-shrink:0;}
    .pv-toolbar-title{font-size:13px;font-weight:600;color:var(--blue);flex:1;}
    .view-toggle{display:flex;gap:2px;background:#F1F5F9;border-radius:6px;padding:3px;}
    .vtbtn{padding:5px 10px;border:none;background:transparent;border-radius:5px;font-size:12px;font-family:inherit;color:var(--muted);cursor:pointer;font-weight:500;transition:all var(--t);}
    .vtbtn.on{background:white;color:var(--blue);font-weight:600;box-shadow:0 1px 3px rgba(0,0,0,0.1);}
    .btn-dl{display:flex;align-items:center;gap:5px;padding:7px 13px;background:var(--green);color:white;border:none;border-radius:6px;font-size:12px;font-family:inherit;font-weight:600;cursor:pointer;transition:background var(--t);}
    .btn-dl:hover{background:#047857;}
    .pv-body{flex:1;overflow:hidden;padding:14px 16px;}
    .pv-placeholder{height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;}
    .pv-placeholder .ico{font-size:60px;}.pv-placeholder .txt{font-size:14px;color:#94A3B8;text-align:center;line-height:1.7;}
    .pv-loading{display:none;height:100%;flex-direction:column;align-items:center;justify-content:center;gap:20px;}
    .spinner{width:42px;height:42px;border:3px solid #E2E8F0;border-top-color:var(--blue-light);border-radius:50%;animation:spin 0.8s linear infinite;}
    .pv-loading p{color:var(--muted);font-size:14px;}
    @keyframes spin{to{transform:rotate(360deg);}}
    .single-view{height:100%;overflow-y:auto;display:none;}
    .single-view::-webkit-scrollbar{width:6px;}.single-view::-webkit-scrollbar-thumb{background:#CBD5E1;border-radius:3px;}
    .compare-view{height:100%;display:none;gap:10px;}
    .cmp-pane{flex:1;display:flex;flex-direction:column;overflow:hidden;border:1px solid var(--border);border-radius:8px;}
    .cmp-head{padding:7px 13px;background:#F8FAFC;border-bottom:1px solid var(--border);font-size:12px;font-weight:600;color:var(--muted);flex-shrink:0;}
    .cmp-head.opt{color:var(--blue);background:var(--blue-bg);}
    .cmp-body{flex:1;overflow-y:auto;padding:12px 13px;}
    .cmp-body::-webkit-scrollbar{width:4px;}.cmp-body::-webkit-scrollbar-thumb{background:#CBD5E1;border-radius:2px;}
    .resume-preview{line-height:1.75;font-size:13px;}
    .resume-preview h1.resume-name{font-size:20px;text-align:center;margin-bottom:4px;color:#111827;font-weight:700;}
    .resume-preview h2.resume-section{font-size:14px;color:var(--blue);border-bottom:2px solid var(--blue);padding-bottom:3px;margin:18px 0 9px;font-weight:700;}
    .resume-preview h3.resume-subsection{font-size:13px;font-weight:600;margin:10px 0 3px;}
    .resume-preview li{margin-left:18px;margin-bottom:3px;color:#475569;}
    .resume-preview p{color:#475569;margin-bottom:4px;}
    .resume-preview hr{border:none;border-top:1px solid var(--border);margin:10px 0;}
  </style>
</head>
<body>

<header class="app-header">
  <button class="btn-hist" id="histToggle" onclick="toggleHist()">
    📋 历史记录
    {% if history %}<span class="hbadge">{{ history|length }}</span>{% endif %}
  </button>
  <span class="header-title">简历优化助手</span>
  <span class="header-sub">基于 Claude AI</span>
</header>

<div class="app-body">
  <aside class="hist-sidebar" id="histSidebar">
    <div class="hist-head">优化历史</div>
    <div class="hist-list" id="histList">
      {% if history %}
        {% for item in history %}
        <div class="hist-item" data-id="{{ item.id }}" onclick="loadHist('{{ item.id }}', this)">
          <div class="hist-title">{{ item.job_title }}</div>
          <div class="hist-time">{{ item.timestamp }}</div>
        </div>
        {% endfor %}
      {% else %}
        <div class="hist-empty" id="histEmpty">暂无优化记录<br>完成第一次优化后<br>记录将出现在这里</div>
      {% endif %}
    </div>
  </aside>

  <div class="main">
    <div class="input-panel">

      <div class="card">
        <div class="card-head"><div class="card-step">1</div><div class="card-title">基础简历</div></div>
        <div class="card-body">
          <div id="resumeInd" class="resume-ind {{ 'ok' if has_resume else 'none' }}">
            {% if has_resume %}✅ 已上传简历，可直接优化{% else %}⚠️ 请先上传简历{% endif %}
          </div>
          <div class="upload-zone" id="resumeZone">
            <input type="file" id="resumeFile" accept=".docx">
            <div class="upload-icon">📄</div>
            <div class="upload-hint"><strong>点击或拖拽</strong>上传 Word 简历<br>支持 .docx · 最大 10MB</div>
          </div>
          <div class="upload-fb" id="resumeFb"></div>
        </div>
      </div>

      <div class="card">
        <div class="card-head"><div class="card-step">2</div><div class="card-title">目标岗位描述</div></div>
        <div class="card-body">
          <div class="tab-bar">
            <button class="tab-btn on" onclick="switchTab('text',this)">📝 文字</button>
            <button class="tab-btn" onclick="switchTab('image',this)">🖼️ 图片</button>
            <button class="tab-btn" onclick="switchTab('url',this)">🔗 链接</button>
          </div>
          <div class="tab-pane on" id="tab-text">
            <textarea id="jobDesc" placeholder="粘贴招聘 JD（职位描述）…&#10;&#10;例如：&#10;岗位：高级前端工程师&#10;要求：5年以上经验，熟悉 Vue3/React…"></textarea>
          </div>
          <div class="tab-pane" id="tab-image">
            <div class="img-thumb" id="imgThumb"><img id="imgPreview" src="" alt="预览"></div>
            <div class="img-zone" id="imgZone">
              <input type="file" id="jdImg" accept="image/*">
              <div style="font-size:26px;margin-bottom:5px">🖼️</div>
              <div class="upload-hint"><strong>点击或拖拽</strong>上传 JD 截图<br>支持 jpg / png / webp</div>
            </div>
            <div class="inline-load" id="imgLoad"><div class="dots"><span></span><span></span><span></span></div>Claude 正在识别图片内容…</div>
            <div id="imgExtWrap" style="display:none;margin-top:10px;"><div class="ext-label">已提取文字（可编辑）</div><textarea id="imgExtText" style="min-height:90px;" placeholder="提取的 JD 内容…"></textarea></div>
            <div class="err-msg" id="imgErr"></div>
          </div>
          <div class="tab-pane" id="tab-url">
            <div class="url-row"><input type="url" id="jdUrl" placeholder="https://www.example.com/job/..."><button class="btn-fetch" id="fetchBtn" onclick="fetchUrl()">获取内容</button></div>
            <div class="inline-load" id="urlLoad"><div class="dots"><span></span><span></span><span></span></div>正在获取页面内容…</div>
            <div id="urlExtWrap" style="display:none;"><div class="ext-label">已提取内容（可编辑）</div><textarea id="urlExtText" style="min-height:90px;" placeholder="提取的 JD 内容…"></textarea></div>
            <div class="err-msg" id="urlErr"></div>
          </div>
          <div class="err-msg" id="optErr"></div>
        </div>
      </div>

      <button class="btn-optimize" id="optBtn" onclick="runOptimize()">✨ 开始优化简历</button>
    </div>

    <div class="preview-panel">
      <div class="card preview-card">
        <div class="pv-toolbar">
          <div class="pv-toolbar-title">③ 优化结果预览</div>
          <div class="view-toggle" id="viewToggle" style="display:none;">
            <button class="vtbtn on" id="btnSingle" onclick="setView('single')">📄 单栏</button>
            <button class="vtbtn" id="btnCompare" onclick="setView('compare')">⚖️ 对比</button>
          </div>
          <button class="btn-dl" id="dlBtn" style="display:none;" onclick="dlResume()">⬇ 下载 Word</button>
        </div>
        <div class="pv-body">
          <div class="pv-placeholder" id="pvPlaceholder"><div class="ico">📋</div><div class="txt">输入岗位描述后<br>点击「开始优化」<br>结果将在这里展示</div></div>
          <div class="pv-loading" id="pvLoading"><div class="spinner"></div><p>Claude 正在分析岗位要求并优化简历…</p></div>
          <div class="single-view" id="singleView"><div class="resume-preview" id="singleContent"></div></div>
          <div class="compare-view" id="compareView">
            <div class="cmp-pane"><div class="cmp-head">原始简历</div><div class="cmp-body"><div class="resume-preview" id="cmpOrig"></div></div></div>
            <div class="cmp-pane"><div class="cmp-head opt">✨ 优化后简历</div><div class="cmp-body"><div class="resume-preview" id="cmpOpt"></div></div></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>

<script>
  var dlToken=null,curView='single',activeHistEl=null,activeTab='text';

  function toggleHist(){var s=document.getElementById('histSidebar'),b=document.getElementById('histToggle');s.classList.toggle('open');b.classList.toggle('on');}

  function addHistItem(item){
    var list=document.getElementById('histList'),empty=document.getElementById('histEmpty');
    if(empty)empty.remove();
    var el=document.createElement('div');el.className='hist-item';el.dataset.id=item.id;
    el.onclick=function(){loadHist(item.id,el);};
    el.innerHTML='<div class="hist-title">'+esc(item.job_title)+'</div><div class="hist-time">'+esc(item.timestamp)+'</div>';
    list.insertBefore(el,list.firstChild);setActiveHist(el);
  }
  function setActiveHist(el){if(activeHistEl)activeHistEl.classList.remove('active');activeHistEl=el;if(el)el.classList.add('active');}
  function loadHist(id,el){
    setActiveHist(el);
    fetch('/history/'+id).then(function(r){return r.json();}).then(function(data){
      if(data.error)return;dlToken=data.download_token;showResults(data.html_preview,data.original_html);
    });
  }

  function switchTab(tab,btn){
    document.querySelectorAll('.tab-btn').forEach(function(b){b.classList.remove('on');});
    document.querySelectorAll('.tab-pane').forEach(function(p){p.classList.remove('on');});
    btn.classList.add('on');document.getElementById('tab-'+tab).classList.add('on');activeTab=tab;
  }
  function getJd(){
    if(activeTab==='text')return document.getElementById('jobDesc').value.trim();
    if(activeTab==='image')return document.getElementById('imgExtText').value.trim();
    return document.getElementById('urlExtText').value.trim();
  }

  var resumeZone=document.getElementById('resumeZone');
  document.getElementById('resumeFile').addEventListener('change',function(){if(this.files[0])uploadResume(this.files[0]);});
  resumeZone.addEventListener('dragover',function(e){e.preventDefault();resumeZone.classList.add('drag-over');});
  resumeZone.addEventListener('dragleave',function(){resumeZone.classList.remove('drag-over');});
  resumeZone.addEventListener('drop',function(e){e.preventDefault();resumeZone.classList.remove('drag-over');if(e.dataTransfer.files[0])uploadResume(e.dataTransfer.files[0]);});
  function uploadResume(file){
    var fb=document.getElementById('resumeFb');
    if(!file.name.endsWith('.docx')){fb.className='upload-fb err';fb.textContent='请上传 .docx 格式的文件';return;}
    fb.className='upload-fb';fb.textContent='上传中\u2026';fb.style.display='block';
    var fd=new FormData();fd.append('file',file);
    fetch('/upload-resume',{method:'POST',body:fd}).then(function(r){return r.json();}).then(function(data){
      if(data.success){fb.className='upload-fb ok';fb.textContent='\u2705 上传成功！\n'+data.preview;var ind=document.getElementById('resumeInd');ind.className='resume-ind ok';ind.textContent='\u2705 已上传简历，可直接优化';}
      else{fb.className='upload-fb err';fb.textContent=data.error||'上传失败';}
    }).catch(function(){fb.className='upload-fb err';fb.textContent='网络错误，请重试';});
  }

  var imgZone=document.getElementById('imgZone');
  document.getElementById('jdImg').addEventListener('change',function(){if(this.files[0])handleJdImg(this.files[0]);});
  imgZone.addEventListener('dragover',function(e){e.preventDefault();imgZone.classList.add('drag-over');});
  imgZone.addEventListener('dragleave',function(){imgZone.classList.remove('drag-over');});
  imgZone.addEventListener('drop',function(e){e.preventDefault();imgZone.classList.remove('drag-over');if(e.dataTransfer.files[0])handleJdImg(e.dataTransfer.files[0]);});
  function handleJdImg(file){
    var reader=new FileReader();
    reader.onload=function(e){document.getElementById('imgPreview').src=e.target.result;document.getElementById('imgThumb').classList.add('show');};
    reader.readAsDataURL(file);
    document.getElementById('imgLoad').classList.add('show');
    document.getElementById('imgExtWrap').style.display='none';
    document.getElementById('imgErr').style.display='none';
    var fd=new FormData();fd.append('file',file);
    fetch('/extract-jd-image',{method:'POST',body:fd}).then(function(r){return r.json();}).then(function(data){
      document.getElementById('imgLoad').classList.remove('show');
      if(data.success){document.getElementById('imgExtText').value=data.jd_text;document.getElementById('imgExtWrap').style.display='block';}
      else{document.getElementById('imgErr').textContent=data.error||'识别失败';document.getElementById('imgErr').style.display='block';}
    }).catch(function(){document.getElementById('imgLoad').classList.remove('show');document.getElementById('imgErr').textContent='网络错误';document.getElementById('imgErr').style.display='block';});
  }

  function fetchUrl(){
    var url=document.getElementById('jdUrl').value.trim(),err=document.getElementById('urlErr');
    if(!url){err.textContent='请输入链接';err.style.display='block';return;}
    err.style.display='none';
    document.getElementById('urlLoad').classList.add('show');
    document.getElementById('urlExtWrap').style.display='none';
    document.getElementById('fetchBtn').disabled=true;
    fetch('/extract-jd-url',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({url:url})})
      .then(function(r){return r.json();}).then(function(data){
        document.getElementById('urlLoad').classList.remove('show');document.getElementById('fetchBtn').disabled=false;
        if(data.success){document.getElementById('urlExtText').value=data.jd_text;document.getElementById('urlExtWrap').style.display='block';}
        else{err.textContent=data.error||'获取失败';err.style.display='block';}
      }).catch(function(){document.getElementById('urlLoad').classList.remove('show');document.getElementById('fetchBtn').disabled=false;err.textContent='网络错误';err.style.display='block';});
  }

  function runOptimize(){
    var jd=getJd(),err=document.getElementById('optErr');
    if(!jd){err.textContent='请先填写或提取岗位描述';err.style.display='block';return;}
    err.style.display='none';
    var btn=document.getElementById('optBtn');btn.disabled=true;btn.textContent='\u23f3 优化中\u2026';
    pvState('loading');
    fetch('/optimize',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({job_description:jd})})
      .then(function(r){return r.json();}).then(function(data){
        btn.disabled=false;btn.textContent='\u2728 开始优化简历';
        if(data.success){dlToken=data.download_token;showResults(data.html_preview,data.original_html);if(data.history_item)addHistItem(data.history_item);}
        else{err.textContent=data.error||'优化失败';err.style.display='block';pvState('placeholder');}
      }).catch(function(){btn.disabled=false;btn.textContent='\u2728 开始优化简历';err.textContent='网络错误，请重试';err.style.display='block';pvState('placeholder');});
  }

  function showResults(html,origHtml){
    document.getElementById('singleContent').innerHTML=html;
    document.getElementById('cmpOpt').innerHTML=html;
    document.getElementById('cmpOrig').innerHTML=origHtml;
    document.getElementById('viewToggle').style.display='flex';
    document.getElementById('dlBtn').style.display='flex';
    pvState('result');
  }

  function setView(v){
    curView=v;
    document.getElementById('btnSingle').classList.toggle('on',v==='single');
    document.getElementById('btnCompare').classList.toggle('on',v==='compare');
    document.getElementById('singleView').style.display=v==='single'?'block':'none';
    document.getElementById('compareView').style.display=v==='compare'?'flex':'none';
  }

  function pvState(s){
    document.getElementById('pvPlaceholder').style.display=s==='placeholder'?'flex':'none';
    document.getElementById('pvLoading').style.display=s==='loading'?'flex':'none';
    document.getElementById('singleView').style.display=(s==='result'&&curView==='single')?'block':'none';
    document.getElementById('compareView').style.display=(s==='result'&&curView==='compare')?'flex':'none';
  }

  function dlResume(){if(dlToken)window.location.href='/download/'+dlToken;}
  function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
</script>
</body>
</html>"""

with open("C:/Users/master/resume-optimizer/templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Written", len(html), "bytes")
