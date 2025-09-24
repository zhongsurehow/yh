document.addEventListener('DOMContentLoaded', () => {
    const socket = io();

    // --- DOM Elements ---
    const gameStatusEl = document.getElementById('game-status');
    const currentPlayerEl = document.getElementById('current-player');
    const playersListEl = document.getElementById('players-list');
    const playerHandEl = document.getElementById('player-hand');
    const gameLogEl = document.getElementById('game-log');

    const createGameBtn = document.getElementById('create-game-btn');
    const playerNameInput = document.getElementById('player-name');
    const startGameBtn = document.getElementById('start-game-btn');
    const aiCountInput = document.getElementById('ai-count');
    const aiDifficultySelect = document.getElementById('ai-difficulty');
    const requestHintBtn = document.getElementById('request-hint-btn');
    const aiSettingsEl = document.getElementById('ai-settings');

    const gameActionsEl = document.getElementById('game-actions');
    const lobbyControlsEl = document.getElementById('lobby-controls');
    const gameIdInput = document.getElementById('game-id-input');
    const joinGameBtn = document.getElementById('join-game-btn');
    const aiThinkingEl = document.getElementById('ai-thinking');
    const aiHintEl = document.getElementById('ai-hint');

    // --- Game State ---
    let selected_card_id = null;
    let my_player_id = null;
    let is_moving = false;
    let current_game_id = null;

    // --- Socket Event Handlers ---
    socket.on('connect', () => {
        console.log('Connected to server!');
    });

    socket.on('daily_hexagram', (hexagram) => {
        const nameEl = document.getElementById('daily-hexagram-name');
        const descEl = document.getElementById('daily-hexagram-desc');
        if (nameEl && descEl) {
            nameEl.textContent = `今日之卦: ${hexagram.name}`;
            descEl.textContent = hexagram.description;
        }
    });

    socket.on('game_created', (data) => {
        current_game_id = data.game_id;
        addLog(`游戏创建成功！游戏ID: ${current_game_id}`);
        addLog(data.message || '您已自动加入游戏');
        
        // 显示AI设置面板，让玩家可以添加AI对手
        if (aiSettingsEl) {
            aiSettingsEl.style.display = 'block';
        }
        
        // 隐藏创建游戏按钮
        if (createGameBtn) {
            createGameBtn.style.display = 'none';
        }
    });

    socket.on('player_assignment', (data) => {
        my_player_id = data.player_id;
        console.log(`Assigned to player: ${my_player_id}`);
        addLog(`You have been assigned to player: ${my_player_id}`);
    });

    socket.on('game_state_update', (gameState) => {
        console.log('Received game state update:', gameState);
        lobbyControlsEl.style.display = 'none';
        gameActionsEl.style.display = 'block';
        document.getElementById('game-info').innerHTML = `
            <p><strong>Game ID:</strong> ${gameState.game_id}</p>
            <p><strong>Status:</strong> <span id="game-status">${gameState.status}</span></p>
            <p><strong>Current Player:</strong> <span id="current-player"></span></p>
            <p><strong>Deck:</strong> ${gameState.deck.length} cards</p>
        `;
        updateUI(gameState);
    });

    socket.on('error', (data) => {
        console.error('Server Error:', data.message);
        addLog(`Error: ${data.message}`);
    });

    socket.on('game_over', (gameState) => {
        const modal = document.getElementById('game-over-modal');
        const winnerEl = document.getElementById('winner-announcement');
        const winner = gameState.players[gameState.winner];
        winnerEl.textContent = `The winner is ${winner.name}!`;
        modal.style.display = 'flex';
    });

    // AI相关事件监听器
    socket.on('ai_thinking', (data) => {
        if (aiThinkingEl) {
            // 添加淡入动画
            aiThinkingEl.style.opacity = '0';
            aiThinkingEl.style.transform = 'translateX(100%)';
            
            aiThinkingEl.innerHTML = `
                <div class="ai-thinking-panel">
                    <h4>${getPersonalityName(data.personality)} 正在思考...</h4>
                    <p><strong>🎭 性格特征:</strong> ${getPersonalityDescription(data.personality)}</p>
                    <p><strong>🧠 当前思路:</strong> ${data.reasoning}</p>
                    <p><strong>📊 信心指数:</strong> ${Math.round(data.confidence * 100)}%</p>
                    <p><strong>⏱️ 思考深度:</strong> ${getThinkingDepth(data.confidence)}</p>
                    <div class="thinking-animation">
                        <span class="thinking-dots"></span>
                    </div>
                </div>
            `;
            
            aiThinkingEl.style.display = 'block';
            
            // 触发动画
            setTimeout(() => {
                aiThinkingEl.style.transition = 'all 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55)';
                aiThinkingEl.style.opacity = '1';
                aiThinkingEl.style.transform = 'translateX(0)';
            }, 10);
        }
        addLog(`🤖 ${data.player_id}: ${data.reasoning}`, 'ai-thinking');
    });

    socket.on('ai_action_executed', (data) => {
        if (aiThinkingEl) {
            aiThinkingEl.style.display = 'none';
        }
        
        const actionDesc = getActionDescription(data.action);
        addLog(`🤖 ${data.player_id} 执行了: ${actionDesc}`);
        
        // 显示AI行动结果
        if (data.result && data.result.message) {
            addLog(`结果: ${data.result.message}`);
        }
    });

    socket.on('ai_hint', (data) => {
        if (aiHintEl) {
            const actionDesc = getActionDescription(data.suggested_action);
            aiHintEl.innerHTML = `
                <div class="ai-hint-panel">
                    <h4>💡 AI建议</h4>
                    <p><strong>建议行动:</strong> ${actionDesc}</p>
                    <p><strong>理由:</strong> ${data.reasoning}</p>
                    <p><strong>信心度:</strong> ${Math.round(data.confidence * 100)}%</p>
                    <button onclick="this.parentElement.parentElement.style.display='none'">关闭</button>
                </div>
            `;
            aiHintEl.style.display = 'block';
        }
    });

    // --- UI Update Functions ---
    function updateUI(gameState) {
        if (!gameState) {
            gameStatusEl.textContent = 'Game not started';
            return;
        }

        // Update game status
        gameStatusEl.textContent = gameState.status;
        const currentPlayer = gameState.players[gameState.current_player_id];
        currentPlayerEl.textContent = currentPlayer ? currentPlayer.name : 'N/A';

        // This logic is now handled by the game_state_update handler

        // Update players list
        playersListEl.innerHTML = '';
        for (const playerId in gameState.players) {
            const player = gameState.players[playerId];
            const playerDiv = document.createElement('div');
            playerDiv.className = 'player';
            if (playerId === gameState.current_player_id) {
                playerDiv.classList.add('active');
            }
            playerDiv.innerHTML = `
                <h4>${player.name} ${playerId === my_player_id ? '(You)' : ''}</h4>
                <p>Health: ${player.health}</p>
                <p>Qi: ${player.qi}</p>
                <p>Dao: ${player.dao}</p>
                <p>Hand: ${player.hand.length} cards</p>
            `;
            playersListEl.appendChild(playerDiv);
        }

        // Update Wuxing element display
        const wuxingEl = document.getElementById('wuxing-element');
        if (wuxingEl) {
            wuxingEl.textContent = gameState.wuxing;
        }

        // Update this client's player hand
        const me = gameState.players[my_player_id];
        playerHandEl.innerHTML = '';
        if (me) {
            me.hand.forEach(card => {
                const cardDiv = document.createElement('div');
                cardDiv.className = 'card';
                if (card.element === gameState.wuxing) {
                    cardDiv.classList.add('boosted');
                }
                cardDiv.dataset.cardId = card.id;
                cardDiv.innerHTML = `
                    <strong>${card.name}</strong>
                    <p>${card.description}</p>
                    <small>Cost: ${card.cost}</small>
                `;
                cardDiv.addEventListener('click', () => {
                    // Deselect previous card
                    const currentlySelected = document.querySelector('.card.selected');
                    if (currentlySelected) {
                        currentlySelected.classList.remove('selected');
                    }
                    // Select new card
                    cardDiv.classList.add('selected');
                    selected_card_id = card.id;
                });
                playerHandEl.appendChild(cardDiv);
            });
        }

        // Update logs
        gameLogEl.innerHTML = '';
        if (gameState.logs) {
            gameState.logs.forEach(log => addLog(log));
        }

        // Update board highlights
        document.querySelectorAll('.palace').forEach(p => p.classList.remove('player-here'));
        if (me && me.position) {
            const playerPalace = document.querySelector(`.palace[data-pos="${me.position}"]`);
            if (playerPalace) {
                playerPalace.classList.add('player-here');
            }
        }
    }

    function addLog(log) {
        const logEntry = document.createElement('div');
        logEntry.classList.add('log-entry', `log-action-${log.action_type.toLowerCase()}`);

        let html = `<span class="log-turn">T${log.turn}</span>`;
        if (log.player_id) {
            html += `<span class="log-player">P${log.player_id.slice(-2)}</span>`;
        }
        html += `<span class="log-message">${log.message}</span>`;

        logEntry.innerHTML = html;
        gameLogEl.appendChild(logEntry);
        // 使用节流优化滚动性能
        const scrollToBottom = throttle(() => {
            gameLogEl.scrollTop = gameLogEl.scrollHeight;
        }, 100);
        scrollToBottom(); // Auto-scroll
    }

    // AI相关辅助函数
    function getPersonalityName(personality) {
        const personalities = {
            'sage': '贤者 - 平衡智慧',
            'warrior': '武者 - 勇猛进取',
            'scholar': '学者 - 博学深思',
            'strategist': '谋士 - 深谋远虑'
        };
        return personalities[personality] || personality;
    }

    function getActionDescription(action) {
        switch (action.action) {
            case 'play_card':
                return `出牌: ${action.card?.name || '未知卡牌'}`;
            case 'meditate':
                return '冥想 - 恢复气值和平衡';
            case 'study':
                return '学习 - 增加道行并抽牌';
            case 'move':
                return `移动到 ${action.position} 位`;
            case 'strategic_action':
                return `使用策略: ${action.strategy}`;
            default:
                return '未知行动';
        }
    }

    function getPersonalityDescription(personality) {
        const descriptions = {
            'sage': '智慧与平衡并重，善于洞察全局',
            'warrior': '勇猛果敢，偏好直接攻击策略',
            'scholar': '博学深思，注重长远发展',
            'strategist': '深谋远虑，精通三十六计'
        };
        return descriptions[personality] || '神秘的AI性格';
    }

    function getThinkingDepth(confidence) {
        if (confidence >= 0.8) return '深度分析 🔥';
        if (confidence >= 0.6) return '仔细考虑 💡';
        if (confidence >= 0.4) return '初步思考 🤔';
        return '探索中... 🌟';
    }

    // 性能优化工具函数
    function debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    function throttle(func, limit) {
        let inThrottle;
        return function() {
            const args = arguments;
            const context = this;
            if (!inThrottle) {
                func.apply(context, args);
                inThrottle = true;
                setTimeout(() => inThrottle = false, limit);
            }
        }
    }

    // 增强的日志函数
    function addLog(message, type = 'normal') {
        const logEntry = document.createElement('div');
        logEntry.className = `log-entry log-${type}`;
        
        const timestamp = new Date().toLocaleTimeString();
        logEntry.innerHTML = `
            <span class="log-time">[${timestamp}]</span>
            <span class="log-message">${message}</span>
        `;
        
        // 添加动画效果
        logEntry.style.opacity = '0';
        logEntry.style.transform = 'translateY(20px)';
        
        gameLogEl.appendChild(logEntry);
        
        // 触发动画
        setTimeout(() => {
            logEntry.style.transition = 'all 0.3s ease-out';
            logEntry.style.opacity = '1';
            logEntry.style.transform = 'translateY(0)';
        }, 10);
        
        gameLogEl.scrollTop = gameLogEl.scrollHeight;
        
        // 限制日志条目数量
        const maxLogEntries = 100;
        while (gameLogEl.children.length > maxLogEntries) {
            gameLogEl.removeChild(gameLogEl.firstChild);
        }
    }

    // 键盘导航支持
    let currentFocusIndex = 0;
    const focusableElements = [];

    function updateFocusableElements() {
        focusableElements.length = 0;
        const elements = document.querySelectorAll('button:not([disabled]), .palace, .card, a, input');
        elements.forEach(el => focusableElements.push(el));
    }

    function focusElement(index) {
        if (focusableElements[index]) {
            focusableElements[index].focus();
            currentFocusIndex = index;
        }
    }

    // 键盘事件监听
    document.addEventListener('keydown', (e) => {
        // 更新可聚焦元素列表
        updateFocusableElements();

        switch(e.key) {
            case 'Tab':
                // Tab键导航由浏览器处理
                break;
            case 'ArrowUp':
                e.preventDefault();
                currentFocusIndex = Math.max(0, currentFocusIndex - 1);
                focusElement(currentFocusIndex);
                break;
            case 'ArrowDown':
                e.preventDefault();
                currentFocusIndex = Math.min(focusableElements.length - 1, currentFocusIndex + 1);
                focusElement(currentFocusIndex);
                break;
            case 'Enter':
            case ' ':
                if (document.activeElement && (document.activeElement.tagName === 'BUTTON' || document.activeElement.classList.contains('palace'))) {
                    e.preventDefault();
                    document.activeElement.click();
                }
                break;
            case 'Escape':
                // 关闭模态框或取消选择
                if (selected_card_id) {
                    selected_card_id = null;
                    updateCardSelection();
                }
                break;
        }
    });

    // 初始化焦点
    updateFocusableElements();

    // 请求AI建议
    if (requestHintBtn) {
        requestHintBtn.addEventListener('click', () => {
            if (current_game_id && my_player_id) {
                socket.emit('request_ai_hint', {
                    game_id: current_game_id,
                    player_id: my_player_id
                });
            } else {
                addLog('请先加入游戏');
            }
        });
    }

    // --- Event Listeners ---
    if (createGameBtn) {
        createGameBtn.addEventListener('click', () => {
            const playerName = playerNameInput?.value.trim() || '修行者';
            
            addLog(`正在创建游戏，玩家姓名: ${playerName}`);
            socket.emit('create_game', { 
                player_name: playerName
            });
        });
    }

    if (startGameBtn) {
        startGameBtn.addEventListener('click', () => {
            if (!current_game_id) {
                addLog('请先创建或加入游戏');
                return;
            }
            
            const aiCount = parseInt(aiCountInput?.value) || 0;
            const aiDifficulty = aiDifficultySelect?.value || 'normal';
            
            socket.emit('start_game', { 
                game_id: current_game_id,
                ai_count: aiCount,
                ai_difficulty: aiDifficulty
            });
        });
    }

    if (joinGameBtn) {
        joinGameBtn.addEventListener('click', () => {
            const gameId = gameIdInput.value.trim();
            if (gameId) {
                addLog(`Joining game: ${gameId}`);
                socket.emit('join_game', { game_id: gameId });
            } else {
                alert('Please enter a Game ID.');
            }
        });
    }

    document.getElementById('play-card-btn').addEventListener('click', () => {
        if (selected_card_id) {
            socket.emit('player_action', { action: 'play_card', card_id: selected_card_id });
            selected_card_id = null; // Deselect after playing
        } else {
            alert('Please select a card to play.');
        }
    });

    document.getElementById('meditate-btn').addEventListener('click', () => {
        socket.emit('player_action', { action: 'meditate' });
    });

    document.getElementById('move-btn').addEventListener('click', () => {
        is_moving = true;
        addLog('Select a palace to move to.');
        // Maybe add a visual indicator that we are in "move mode"
    });

    document.querySelectorAll('.palace').forEach(palace => {
        palace.addEventListener('click', () => {
            if (is_moving) {
                const position = parseInt(palace.dataset.pos, 10);
                socket.emit('player_action', { action: 'move', position: position });
                is_moving = false;
            }
        });
    });

    document.getElementById('study-btn').addEventListener('click', () => {
        socket.emit('player_action', { action: 'study' });
    });

    document.getElementById('end-turn-btn').addEventListener('click', () => {
        socket.emit('player_action', { action: 'end_turn' });
    });

    document.getElementById('close-modal-btn').addEventListener('click', () => {
        document.getElementById('game-over-modal').style.display = 'none';
        // Maybe reset the lobby UI here
        lobbyControlsEl.style.display = 'block';
    });
});
