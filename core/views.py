from pathlib import Path

from django.conf import settings
from django.contrib import messages
from django.db.models import Q, Sum, Count
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify

from teams.models import Team
from players.models import Player, BattingStats, BowlingStats, PlayerMatchStats
from players.forms import PlayerForm
from matches.models import Match, PointsTable


def home(request):
    return render(request, 'index.html', {'teams': Team.objects.all()})


def teams_page(request):
    return render(request, 'teams.html', {'teams': Team.objects.all()})


def team_detail(request, team_id):
    team = get_object_or_404(Team, id=team_id)
    players = team.players.all()
    form = PlayerForm()
    query = request.GET.get('q', '').strip()
    role = request.GET.get('role', '').strip()
    if query:
        players = players.filter(name__icontains=query)
    if role:
        players = players.filter(role=role)
    return render(request, 'team_detail.html', {
        'team': team,
        'players': players,
        'form': form,
        'search_query': query,
        'selected_role': role,
        'role_choices': Player.ROLE_CHOICES,
    })


def add_player(request, team_id):
    team = get_object_or_404(Team, id=team_id)
    if request.method != 'POST':
        return redirect('team_detail', team_id=team.id)

    form = PlayerForm(request.POST, request.FILES)
    if form.is_valid():
        player = form.save(commit=False)
        player.team = team
        photo = form.cleaned_data.get('photo_file')
        if photo:
            extension = Path(photo.name).suffix.lower()
            filename = f'{slugify(player.name)}{extension}'
            image_dir = Path(settings.BASE_DIR) / 'static' / 'images' / 'players'
            image_dir.mkdir(parents=True, exist_ok=True)
            destination = image_dir / filename
            counter = 1
            while destination.exists():
                filename = f'{slugify(player.name)}-{counter}{extension}'
                destination = image_dir / filename
                counter += 1
            with destination.open('wb+') as target:
                for chunk in photo.chunks():
                    target.write(chunk)
            player.photo = f'images/players/{filename}'
        player.save()
        messages.success(request, f'{player.name} has been added to {team.short_name}.')
    else:
        for field, errors in form.errors.items():
            for error in errors:
                messages.error(request, f'{form.fields[field].label if field in form.fields else field}: {error}')
    return redirect('team_detail', team_id=team.id)


def edit_player(request, player_id):
    player = get_object_or_404(Player.objects.select_related('team'), id=player_id)
    if request.method == 'POST':
        form = PlayerForm(request.POST, request.FILES, instance=player)
        if form.is_valid():
            updated_player = form.save(commit=False)
            photo = form.cleaned_data.get('photo_file')
            if photo:
                extension = Path(photo.name).suffix.lower()
                filename = f'{slugify(updated_player.name)}{extension}'
                image_dir = Path(settings.BASE_DIR) / 'static' / 'images' / 'players'
                image_dir.mkdir(parents=True, exist_ok=True)
                destination = image_dir / filename
                counter = 1
                while destination.exists():
                    filename = f'{slugify(updated_player.name)}-{counter}{extension}'
                    destination = image_dir / filename
                    counter += 1
                with destination.open('wb+') as target:
                    for chunk in photo.chunks():
                        target.write(chunk)
                updated_player.photo = f'images/players/{filename}'
            updated_player.save()
            messages.success(request, f'{updated_player.name} has been updated.')
            return redirect('team_detail', team_id=updated_player.team_id)
    else:
        form = PlayerForm(instance=player)
    return render(request, 'player_form.html', {
        'form': form, 'player': player, 'team': player.team, 'page_title': 'Edit Player'
    })


def delete_player(request, player_id):
    player = get_object_or_404(Player.objects.select_related('team'), id=player_id)
    team_id = player.team_id
    if request.method == 'POST':
        name = player.name
        player.delete()
        messages.success(request, f'{name} has been removed from the team.')
    return redirect('team_detail', team_id=team_id)


def player_detail(request, player_id):
    player = get_object_or_404(Player.objects.select_related('team'), id=player_id)
    batting_stats = BattingStats.objects.filter(player=player, season=2025)
    bowling_stats = BowlingStats.objects.filter(player=player, season=2025)
    return render(request, 'player_detail.html', {
        'player': player,
        'batting_stats': batting_stats,
        'bowling_stats': bowling_stats
    })


def fixtures_page(request):
    matches = Match.objects.filter(season=2025).select_related(
        'team1', 'team2', 'winner'
    ).order_by('match_number')
    return render(request, 'fixtures.html', {'matches': matches})


def points_page(request):
    points = PointsTable.objects.filter(season=2025).select_related(
        'team'
    ).order_by('-points', '-net_run_rate')
    return render(request, 'points.html', {'points': points})


def statistics_page(request):
    orange_cap = BattingStats.objects.filter(season=2025).select_related(
        'player', 'player__team'
    ).order_by('-runs')[:10]
    purple_cap = BowlingStats.objects.filter(season=2025).select_related(
        'player', 'player__team'
    ).order_by('-wickets')[:10]
    highest_scores = BattingStats.objects.filter(season=2025).select_related(
        'player', 'player__team'
    ).order_by('-highest_score')[:10]
    best_bowling = BowlingStats.objects.filter(season=2025).select_related(
        'player', 'player__team'
    ).order_by('-wickets', 'economy')[:10]
    best_strike_rates = BattingStats.objects.filter(
        season=2025, innings__gt=0
    ).select_related('player', 'player__team').order_by('-strike_rate')[:10]
    return render(request, 'statistics.html', {
        'orange_cap': orange_cap,
        'purple_cap': purple_cap,
        'highest_scores': highest_scores,
        'best_bowling': best_bowling,
        'best_strike_rates': best_strike_rates,
    })


def player_vs_team(request):
    players = Player.objects.select_related('team').all()
    teams = Team.objects.all()

    selected_player = None
    selected_team = None
    performances = []
    summary = None

    player_id = request.GET.get('player')
    team_id = request.GET.get('opponent')

    if player_id:
        selected_player = Player.objects.select_related(
            'team'
        ).filter(id=player_id).first()

    # Exclude the selected player's own team
    available_teams = teams

    if selected_player:
        available_teams = teams.exclude(
            id=selected_player.team_id
        )

    if player_id and team_id:
        selected_team = available_teams.filter(
            id=team_id
        ).first()

        if selected_player and selected_team:

            matches = Match.objects.filter(
                season=2025
            ).filter(
                (Q(team1=selected_player.team, team2=selected_team) |
                 Q(team2=selected_player.team, team1=selected_team))
            )

            performances = PlayerMatchStats.objects.filter(
                player=selected_player,
                match__in=matches
            ).select_related('match').order_by('match__date')

            summary = performances.aggregate(
                total_runs=Sum('runs'),
                total_matches=Count('id'),
                total_fours=Sum('fours'),
                total_sixes=Sum('sixes')
            )

    return render(request, 'player_vs_team.html', {
        'players': players,
        'teams': available_teams,
        'selected_player': selected_player,
        'selected_team': selected_team,
        'performances': performances,
        'summary': summary
    })
